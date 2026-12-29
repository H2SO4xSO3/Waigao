#pragma once
#include "motion.h"
#include "online_link.h"

namespace online {
constexpr int capacity=12, maxName=12, maxChat=96;
// The server never receives textures, meshes or input events. Only display state.
#pragma pack(push,1)
struct Pose {
 float x,y,z;
 int16_t yaw,facing,pitch,phase;
 u8 gait,running,air,lean,salute,bend,flags;
};
#pragma pack(pop)
static_assert(sizeof(Pose)==27);
u8 unit(float v){return u8(lroundf(sat(v)*255));}
int16_t angle(float a){return int16_t(lroundf(std::remainder(a,Tau)*(32766.f/Pi)));}
string packPose(const Player& p,bool fp){
 Pose q{p.p.x,p.p.y,p.p.z,angle(p.yaw),angle(fp?p.yaw:p.facing),angle(p.pitch),angle(p.phase),
        unit(p.gait),unit(p.running),unit(p.air),unit(.5f+.5f*p.lean),unit(p.salute),unit(p.landBend*10.f),u8(p.grounded|(fp<<1))};
 return "P"+string(reinterpret_cast<const char*>(&q),sizeof q);
}
bool unpackPose(Player& p,const char* buf){
 Pose q;memcpy(&q,buf,sizeof q);
 if(!(fabsf(q.x)<=154&&q.y>=-67&&q.y<=377&&q.z>=-2&&q.z<=48&&q.flags<4))return false;
 p.p={q.x,q.y,q.z};p.renderZ=q.z;
 p.yaw=q.yaw*(Pi/32766);p.facing=q.facing*(Pi/32766);p.pitch=q.pitch*(Pi/32766);
 p.phase=q.phase*(Pi/32766);p.grounded=q.flags&1;
 p.gait=q.gait/255.f;p.running=q.running/255.f;p.air=q.air/255.f;p.lean=q.lean/127.5f-1;
 p.salute=q.salute/255.f;p.landBend=q.bend/2550.f;
 return true;
}
struct Member{
 int id=0,skin=0;
 wstring name;
 bool visible=false;
 Player pose{},target{};
 void step(float dt){
  if(!visible)return;
  float k=follow(24.f,dt);
  auto turn=[&](float a,float b){return std::remainder(a+delta(a,b)*k,Tau);};
  pose.p=mix(pose.p,target.p,k);pose.renderZ=pose.p.z;
  pose.clock+=dt;
  pose.facing=turn(pose.facing,target.facing);
  pose.yaw=turn(pose.yaw,target.yaw);pose.pitch=mix(pose.pitch,target.pitch,k);
  pose.phase=turn(pose.phase,target.phase);pose.grounded=target.grounded;
  pose.running=mix(pose.running,target.running,k);pose.gait=mix(pose.gait,target.gait,k);
  pose.air=mix(pose.air,target.air,k);pose.lean=mix(pose.lean,target.lean,k);
  pose.salute=mix(pose.salute,target.salute,k);pose.landBend=mix(pose.landBend,target.landBend,k);
 }
};
struct Chat {
 int id=0,skin=0;
 wstring name,body;
 double time=0;
};
enum class State {Offline,Joining,Playing,Lost};
struct Room {
 State state=State::Offline;
 std::shared_ptr<Link> link;
 Invitation address;
 wstring error;
 bool rename=false;
 std::array<Member,capacity+1> people{};
 std::deque<Chat> history;
 int me=0,limit=capacity,ping=-1;
 double started=0,received=0,sendAt=0,sentAt=0,pingAt=0,lastPoll=0;
 string lastPacket;
 bool live()const{return state==State::Playing;}
 int count()const{
  int n=0;for(const auto& p:people)if(p.id)n++;return n;
 }
 void note(const wstring& body,int id=0){
  if(history.size()>=60)history.pop_front();
  const auto& who=people[id];
  history.push_back({id,who.skin,who.name,body,now()});
 }
 void leave(){
  if(link)link->stop();
  *this=Room{};
 }
 void lost(const wchar_t* reason){
  if(link)link->stop();
  state=State::Lost;error=reason;
 }
 void join(const Invitation& invite,const wstring& nickname,int skin){
  leave();
  if(!invite.valid()){lost(L"邀请格式不对，请重新复制完整邀请");return;}
  if(nickname.empty()||nickname.size()>maxName||skin<0||skin>=characterCount||utf8(nickname).empty()){
   rename=true;lost(L"请输入有效的名字");return;
  }
  address=invite;
  state=State::Joining;
  started=lastPoll=received=now();
  link=Link::start(address,skin,nickname);
 }
 bool chat(const wstring& msg){
  string raw=utf8(msg);
  return live()&&msg.size()<=maxChat&&!raw.empty()&&link&&link->send("T"+raw);
 }
 bool handle(const string& data,double at){
  if(data.empty())return false;
  const auto n=data.size();
  auto id=n>1?int(u8(data[1])):0;
  if(data[0]=='E'&&n==2){
   switch(data[1]){
    case 'D':rename=true;lost(L"这个名字已有人使用，请换一个");break;
    case 'F':lost(L"房间已满，请稍后再试");break;
    case 'K':lost(L"邀请已失效，请让房主重新复制");break;
    case 'V':lost(L"双方版本不一致，请更新游戏");break;
    case 'N':if(live())note(L"这条消息含有不支持的字符");else{rename=true;lost(L"名字含有不支持的字符");}break;
    case 'R':note(L"发言太快，请稍等一会儿");break;
    default:return false;
   }
   return true;
  }
  if(data[0]=='W'){
   if(n!=3||me||id==0||id>u8(data[2])||u8(data[2])>capacity)return false;
   me=id;limit=u8(data[2]);return true;
  }
  if(!me)return false;
  if(data[0]=='S'){
   if((n-1)%(1+sizeof(Pose)))return false;
   for(size_t i=1;i<n;i+=1+sizeof(Pose)){
    int idx=u8(data[i]);if(idx<1||idx>limit||idx==me||!people[idx].id)return false;
    Member& p=people[idx];if(!unpackPose(p.target,data.data()+i+1))return false;
    if(!p.visible||(p.pose.p-p.target.p).len2()>sq(2.35f)){
     p.pose=p.target;p.pose.clock=idx*.73f;p.visible=true;
    }
   }
   return true;
  }
  if(data[0]=='K'&&n==5){
   u32 stamp;memcpy(&stamp,data.data()+1,4);
   ping=int(min<u32>(9999,u32(GetTickCount())-stamp));return true;
  }
  if(id<1||id>limit)return false;
  auto& p=people[id];
  if(data[0]=='J'&&n>=4&&n<=3+4*maxName){
   wstring name=wide(data.substr(3));
   if(p.id||name.empty()||name.size()>maxName||u8(data[2])>=characterCount)return false;
   p.id=id;p.skin=u8(data[2]);p.name=name;
   if(id==me){
    state=State::Playing;
    note(L"已加入房间，按 T 或回车聊天");
   }else if(live())note(name+L" 加入了游戏");
   return true;
  }
  if(data[0]=='L'&&n==2&&id!=me&&p.id){
   note(p.name+L" 离开了游戏");p={};return true;
  }
  if(data[0]=='T'&&n>=3&&n<=2+maxChat*4&&p.id){
   wstring body=wide(data.substr(2));
   if(body.empty()||body.size()>maxChat)return false;
   note(body,id);return true;
  }
  return false;
 }
 void poll(){
  if(!link||!(live()||state==State::Joining))return;
  double t=now();float dt=float(std::clamp(t-lastPoll,0.,.20));lastPoll=t;
  auto pending=link->read();
  for(const string& data:pending){
   received=t;
   if(!handle(data,t)){lost(L"服务器返回的数据异常");return;}
   if(state==State::Lost)return;
  }
  if(link->finished&&pending.empty()){
   lost(live()?L"和服务器的连接已断开":L"连接失败，请检查网络和邀请是否有效");
   return;
  }
  if(t-received>14){lost(L"连接超时，请检查网络后重试");return;}
  if(!live())return;
  for(auto& p:people)if(p.id&&p.id!=me)p.step(dt);
  if(t>pingAt){
   u32 stamp=GetTickCount();
   link->send("K"+string((const char*)&stamp,4));pingAt=t+2;
  }
 }
 void updatePlayer(){
  if(!live()||!link)return;
  double t=now();
  if(t<sendAt)return;
  sendAt=t+.048;
  auto packet=packPose(player,firstPerson);
  if(packet!=lastPacket||t-sentAt>1.0){
   if(link->send(packet)){lastPacket=packet;sentAt=t;}
  }
 }
} room;
}
