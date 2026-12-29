#pragma once
// Opt-in integration tests. Use a dedicated empty server via WAIGAO_TEST_DIR.
// No invitations are logged or transferred through the system clipboard.
namespace nettest {
using namespace hud;
using online::room;
using online::State;
void key(int k,bool press){SendMessageW(window,press?WM_KEYDOWN:WM_KEYUP,k,0);}
void tap(int k){key(k,true);key(k,false);}
void type(const wstring& contents){
 for(auto ch:contents)SendMessageW(window,WM_CHAR,ch,0);
}
void press(Box b){
 auto pt=MAKELPARAM(lroundf(b.cx()*scale),lroundf(b.cy()*scale));
 SendMessageW(window,WM_LBUTTONDOWN,MK_LBUTTON,pt);
 SendMessageW(window,WM_LBUTTONUP,0,pt);
}
void frame(int index){
 render(.016f,true);screenshot(index);
 check(glGetError()==GL_NO_ERROR,"online UI frame GL state");
}
void size(int w,int h){
 SetWindowLongPtrW(window,GWL_STYLE,WS_POPUP);
 SetWindowPos(window,nullptr,0,0,w,h,SWP_NOACTIVATE|SWP_NOZORDER|SWP_NOMOVE|SWP_FRAMECHANGED);
 RECT r{};GetClientRect(window,&r);width=r.right;height=r.bottom;
 viewport(width,height);
 check(width==w&&height==h,"online viewport dimensions");
}
bool got(const online::Room& r,int id,const wstring& msg){
 for(auto& entry:r.history)if(entry.body==msg&&entry.id==id)return true;
 return false;
}
void begin(){
 ready=active=true;
 firstPerson=true;player.warp(0);changeMode(Mode::Entry);cover=0;clockUI=0;
 online::localHost.discover(true);
}
void choose(const wstring& nick,int skin){
 tap(VK_RETURN);tap(VK_DOWN);tap(VK_RETURN);
 check(mode==Mode::Name,"keyboard multiplayer");
 compose::nickname.clear();type(nick);tap(VK_RETURN);tap(VK_HOME);
 for(int i=0;i<skin;i++)tap(VK_RIGHT);
 tap(VK_RETURN);
 check(mode==Mode::Room&&compose::skin==skin,"keyboard selected skin");
}
template<class F>bool wait(F ok,double seconds=16,online::Room* peer=nullptr){
 double timeout=now()+seconds;
 while(now()<timeout){
  pollOnline();
  if(peer)peer->poll();
  if(ok())return true;
  Sleep(5);
 }
 return false;
}
void pages(){
 int index=800;
 for(auto view:{std::pair{1600,900},std::pair{800,460},std::pair{900,1440},
                std::pair{1920,720},std::pair{1024,768},std::pair{2560,1440}}){
  size(view.first,view.second);changeMode(Mode::Entry);compose::nickname.clear();compose::skin=0;
  press({W*.5f,H*startY,unit,unit});frame(index);
  check(mode==Mode::Choice,"left click starts mode selection");
  press(SetupLayout{}.choice(1));check(mode==Mode::Name&&editField(),"name after multiplayer");
  tap(VK_RETURN);check(mode==Mode::Name,"empty name stays on page");
  compose::nickname.preedit=L"lin";tap(VK_RETURN);
  check(mode==Mode::Name,"IME confirmation does not advance form");
  SendMessageW(window,WM_IME_ENDCOMPOSITION,0,0);
  type(L"小😀");tap(VK_BACK);
  check(compose::nickname.value==L"小","surrogate safe editor");
  tap(VK_BACK);
  type(L"  林小满");
  tap(VK_HOME);tap(VK_DELETE);tap(VK_DELETE);tap(VK_END);
  check(compose::nickname.value==L"林小满","UTF-16 name editing");
  compose::message(L"");frame(index+1);
  press(SetupLayout{}.action());check(mode==Mode::Skin,"name confirmation");
  for(int i=0;i<characterCount;i++){
   auto m=SetupLayout{};
   press(m.chip(i));check(compose::skin==i,"click avatar chip");
   if(index==800||i==3)frame(index+2+i);
  }
  tap(VK_LEFT);check(compose::skin==3,"keyboard changes skin");
  press(SetupLayout{}.action());frame(index+7);
  check(mode==Mode::Room,"confirm skin opens room page");
  compose::testClipboard=L"invalid";press(SetupLayout{}.choice(1));
  check(!compose::status().empty()&&room.state==State::Offline,"invalid invitation does not start a connection");
  press(SetupLayout{}.back());check(mode==Mode::Skin&&compose::skin==3,"back to selected skin");
  tap(VK_ESCAPE);check(mode==Mode::Name&&compose::nickname.value==L"林小满","retain name when going back");
  tap(VK_ESCAPE);tap(VK_ESCAPE);check(mode==Mode::Entry,"back to cover");
  index+=10;
 }
 size(1600,900);
}
void onlineCheck(bool remote){
 begin();pages();
 testSetting(CameraRow);testSetting(InterfaceRow);
 tap('O');testClick(SettingsLayout{}.adjust(true));tap('O');
 float chosenSpeed=sensitivity.turn;
 choose(L"林小满",3);
 auto here=online::localHost.here,link=remote?online::localHost.publicLink:here;
 check(here.valid()&&link.valid(),"test server available");
 if(!here.valid()||!link.valid())return;
 press(SetupLayout{}.choice(0));frame(860);
 bool joined=wait([]{return room.live();});
 check(joined&&localSkin==3&&mode==Mode::Walk,"joined from local game menu");
 if(!joined)return;
 check(!firstPerson&&hideHud&&sensitivity.turn==chosenSpeed&&chosenSpeed>MouseSensitivity::original,"room retains camera, HUD and sensitivity choices");
 testSetting(CameraRow);testSetting(InterfaceRow);
 tap('O');testClick(SettingsLayout{}.reset());tap(VK_ESCAPE);
 const auto beforeTimeChange=room.me;
 tap('O');press(SettingsLayout{}.setting(TimeRow));
 press(TimeLayout{}.preset(3));press(TimeLayout{}.toggle());frame(887);
 check(mode==Mode::Time&&campusTime.paused&&campusTime.value()==1260,"local night preview in multiplayer");
 tap('O');for(int i=0;i<150;i++)walkTick(1.f/120);
 check(room.live()&&beforeTimeChange==room.me&&mode==Mode::Walk&&campusTime.value()==1260,"frozen campus clock keeps multiplayer running");
 tap('O');press(SettingsLayout{}.setting(TimeRow));press(TimeLayout{}.toggle());tap('O');
 campusTime.set(570);
 verifySettingsKeys();
 tap('O');verifySettingsKeys();tap(VK_ESCAPE);
 if(swapInterval){
  testSetting(SyncRow);check(!syncOn,"multiplayer can disable sync in settings");
  tap('T');check(compose::typing&&!syncOn,"chat preserves disabled sync");tap(VK_ESCAPE);
  testSetting(SyncRow);check(syncOn,"multiplayer restores sync in settings");
 }
 online::Room peer;
 peer.join(link,L"云朵",2);
 bool two=wait([&]{return peer.live()&&room.count()==2&&peer.people[room.me].visible;},16,&peer);
 check(two&&room.people[peer.me].skin==2&&peer.people[room.me].skin==3,"remote sees selected skin");
 if(!two){room.leave();peer.leave();return;}
 V initial=player.p;
 Player friendPose=player;
 friendPose.p=initial+face(player.yaw)*3.35f+right(player.yaw)*.82f;
 friendPose.facing=friendPose.yaw=player.yaw+Pi;
 peer.link->send(online::packPose(friendPose,true));
 check(wait([&]{return room.people[peer.me].visible;},6,&peer),"received friend on map");
 frame(861);
 check(scene.heads.size()==1&&scene.heads[0].id==peer.me,"first person friend name tag");
 testSetting(CameraRow);frame(862);
 check(scene.heads.size()==2,"third person both names");
 tap('B');check(player.poseTime==0&&!photo.active,"new avatar omits pose");
 tap('T');
 check(compose::typing&&editField()==&compose::chat&&syncOn,"T opens chat and preserves enabled sync");
 verifySettingsKeys();
 for(int k:{87,77,67,72,84,86,81,49,32})tap(k);
 for(int i=0;i<12;i++)walkTick(1.f/120);
 check(mode==Mode::Walk&&!done&&!pendingJump&&!firstPerson&&player.grounded&&(player.p-initial).xy().len()<.01f,
       "typing never triggers movement, jump or shortcuts");
 type(L"去田径场吗？");
 tap(VK_RETURN);
 check(!compose::typing&&wait([&]{return got(peer,room.me,L"去田径场吗？")&&got(room,room.me,L"去田径场吗？");},8,&peer),"chat sent and echoed");
 peer.chat(L"好呀，在卓越广场等我！");
 check(wait([&]{return got(room,peer.me,L"好呀，在卓越广场等我！");},8,&peer),"incoming chat");
 frame(863);tap(VK_RETURN);check(compose::typing&&syncOn,"Enter also opens chat with no settings change");type(L"我就在你旁边");frame(864);
 if(online::localHost.publicLink.valid()){
  compose::testClipboard=online::localHost.publicLink.encode();
  auto before=compose::chat.value;
  key(VK_CONTROL,true);tap('V');key(VK_CONTROL,false);compose::testClipboard.clear();
  check(compose::chat.value==before,"invitation cannot be pasted into chat");
 }
 tap(VK_PRIOR);check(compose::scroll>0,"history scroll");
 tap(VK_NEXT);tap(VK_ESCAPE);
 check(!compose::typing&&compose::chat.value.empty()&&mode==Mode::Walk,"Esc cancels chat without pause");
 tap('M');frame(865);
 auto markers=locatePlayers(MapLayout{},MapLayout{}.plot(player.p));
 check(markers.size()==2&&!overlaps(markers[0].label,markers[1].label),"both names legible on map");
 tap(VK_ESCAPE);tap(VK_ESCAPE);frame(866);
 check(mode==Mode::Pause&&pauseItems()==8&&hover==-1,"multiplayer pause neutral");
 if(online::localHost.publicLink.valid()){
  press(MenuLayout{}.buttonAt(5));
  check(compose::testClipboard==online::localHost.publicLink.encode(),"copy public invitation");
  compose::testClipboard.clear();
 }
 tap(VK_ESCAPE);tap('C');frame(867);tap('C');
 key('D',true);for(int i=0;i<75;i++)walkTick(1.f/120);key('D',false);
 check(wait([&]{return (peer.people[room.me].target.p-initial).xy().len()>.25f;},8,&peer),"movement reaches other client");
 tap('7');
 check(wait([&]{return (peer.people[room.me].target.p-player.p).len()<.1f;},8,&peer),"teleport synchronizes");
 tap('M');frame(868);tap(VK_ESCAPE);frame(869);
 tap('1');noticeLeft=0;
 int idx=870;
 for(auto view:{std::pair{800,460},std::pair{900,1440},std::pair{1920,720},std::pair{2560,1440}}){
  size(view.first,view.second);
  tap('T');type(L"这条消息用于检查不同尺寸下的中文输入和换行效果。");frame(idx);
  tap(VK_ESCAPE);tap('M');frame(idx+1);
  tap(VK_ESCAPE);tap(VK_ESCAPE);frame(idx+2);tap(VK_ESCAPE);
  idx+=3;pollOnline();peer.poll();
 }
 size(1600,900);tap(VK_ESCAPE);press(MenuLayout{}.buttonAt(6));
 check(mode==Mode::Entry&&room.state==State::Offline&&localSkin==0,"leave without shutting down room");
 check(wait([&]{return peer.count()==1;},8,&peer),"player removed");
 choose(L"云朵",1);tap(VK_HOME);tap(VK_RETURN);
 check(wait([]{return mode==Mode::Name;},8,&peer)&&!compose::status().empty(),"duplicate nickname asks for rename");
 peer.leave();
 check(wait([]{return online::room.state==online::State::Offline;}),"duplicate session cleaned up");
 returnTitle();choose(L"夜航",4);tap(VK_HOME);tap(VK_RETURN);
 if(wait([]{return room.live();},8)){
  room.link->stop();tap('T');type(L"掉线中");
  check(wait([]{return mode==Mode::Room;},6)&&room.state==State::Offline&&!compose::typing&&!compose::status().empty(),"lost connection safely releases chat and returns to lobby");
 }else check(false,"rejoin after duplicate");
 returnTitle();
 compose::testClipboard.clear();
}
// Run two separate standalone game processes against a dedicated empty room.
void duo(bool visitor,bool loopback){
 begin();size(1600,900);
 choose(visitor?L"青柠":L"小满",visitor?4:1);
 if(visitor&&!loopback){
  check(online::localHost.publicLink.valid(),"guest has valid public invitation");
  if(!online::localHost.publicLink.valid())return;
  compose::testClipboard=online::localHost.publicLink.encode();
  press(SetupLayout{}.choice(1));compose::testClipboard.clear();
 }else press(SetupLayout{}.choice(0));
 bool ok=wait([]{return room.live();});
 check(ok&&room.me==(visitor?2:1),"independent client connected");
 if(!ok)return;
 int other=visitor?1:2;
 ok=wait([&]{return room.people[other].visible;},40);
 check(ok,"other client visible");if(!ok){room.leave();return;}
 if(loopback&&!visitor){
  tap('O');press(SettingsLayout{}.setting(TimeRow));
  press(TimeLayout{}.preset(3));press(TimeLayout{}.toggle());tap('O');
 }
 if(visitor){
  tap('T');type(L"到啦，你在哪儿？");tap(VK_RETURN);
  check(wait([&]{return got(room,other,L"往前看，我在这！");}),"duo receives host reply");
  frame(891);V p=player.p;
  key('A',true);
  for(int step=0;step<80;step++){walkTick(1.f/120);pollOnline();Sleep(8);}
  key('A',false);pollOnline();
  check((player.p-p).len()>.6f,"native guest moved");
  check(wait([&]{return got(room,other,L"看见你了");}),"host confirms movement");
  if(loopback)check(!campusTime.paused&&campusTime.minute>570.&&campusTime.minute<572.,
                   "guest clock advances in daylight during host night");
  testSetting(CameraRow);frame(892);tap('M');frame(893);
  tap(VK_ESCAPE);tap(VK_ESCAPE);press(MenuLayout{}.buttonAt(6));
 }else{
  check(wait([&]{return got(room,other,L"到啦，你在哪儿？");}),"duo receives guest chat");
  frame(891);auto p=room.people[other].pose.p;
  tap('T');type(L"往前看，我在这！");tap(VK_RETURN);
  check(wait([&]{return (room.people[other].pose.p-p).len()>.65f;}),"host sees movement via network");
  tap('T');type(L"看见你了");tap(VK_RETURN);
  testSetting(CameraRow);frame(892);tap('M');frame(893);
  check(wait([]{return room.count()==1;}),"clear guest marker after disconnect");
  if(loopback)check(campusTime.paused&&campusTime.minute==1260.,"host stays at night through live guest chat and movement");
 }
 room.leave();
}

// Studio views are actual room members photographed with the normal game shaders.
void groupCheck(){
 begin();size(2560,1440);choose(L"奶蛙",0);
 auto endpoint=online::localHost.here;
 check(endpoint.local,"requires a local development room");if(!endpoint.local)return;
 press(SetupLayout{}.choice(0));
 if(!wait([]{return room.live();})||room.me!=1){check(false,"requires an empty room");return;}
 firstPerson=false;
 V center{5.8f,9.7f,.09f};
 std::array<online::Room,online::capacity-1> friends;
 auto point=[](V at,float theta){
  Player p{};p.p=at;
  p.groundZ=p.renderZ=p.p.z=terrain.floorZ(at,at.z+.25f);p.facing=p.yaw=Pi+theta;
  return p;
 };
 auto pump=[&](){
  pollOnline();
  for(auto& r:friends)if(r.link)r.poll();
 };
 auto settle=[&](int count){
  double end=now()+10;
  while(now()<end){
   pump();bool ready=room.count()==count;
   for(int j=0;j<count-1&&ready;j++){
    auto& r=friends[j];ready=r.live()&&room.people[r.me].visible;
   }
   if(ready){
    double t=now()+.36;
    while(now()<t){pump();Sleep(5);}
    return true;
   }
   Sleep(5);
  }
  return false;
 };
 auto seat=[&](int n,int skin,wstring name,Player pos){
  auto& r=friends[n];r.join(endpoint,name,skin);
  if(!wait([&]{return r.live();},5,&r)){check(false,"admit group member");return;}
  r.link->send(online::packPose(pos,false));pump();
 };
 player=point(center+V{-3.25f,0,0},-.36f);
 pollOnline();
 for(int j=0;j<4;j++)seat(j,j+1,characterNames[j+1],point(center+V{(j-1.5f)*1.54f+.81f,0,0},atan2f((j-1.5f)*1.54f,5.90f)));
 check(settle(5),"five skins in one room");
 auto group=[&](int id,V midpoint,float distance,float z,bool show,int n){
  V f=face(0);
  scene.draw(width,height,{midpoint+up*z-f*distance,f,right(0),3.10f,1});
  check(scene.heads.size()==n,"all selected characters in view");
  if(show){
   bool old=hideHud;hideHud=false;
   for(auto& line:room.history)line.time=now()-30;
   draw(width,height);hideHud=old;
  }
  screenshot(id);check(glGetError()==GL_NO_ERROR,"lineup GL state");
 };
 group(900,center,7.86f,.94f,true,5);
 group(901,center,7.86f,.94f,false,5);
 player=point(center+V{-10,0,0},0);
 group(902,center+V{.81f,0,0},5.9f,.74f,false,4);
 for(int j=0;j<4;j++){
  auto pos=point(center+V{(j-1.5f)*1.54f+.81f,0,0},-.74f+atan2f((j-1.5f)*1.54f,5.90f));
  friends[j].link->send(online::packPose(pos,false));
 }
 check(settle(5),"all side profiles received");
 group(903,center+V{.81f,0,0},5.9f,.74f,false,4);
 size(1600,900);player.warp(0);firstPerson=true;
 for(int j=0;j<4;j++)friends[j].link->send(online::packPose(player,false));
 for(int j=4;j<online::capacity-1;j++){
  auto name=wstring(L"校园漫游测试同学")+std::to_wstring(j+2);
  seat(j,(j+1)%characterCount,name,player);
 }
 check(settle(online::capacity),"full room snapshot");
 frame(907);
 check(scene.heads.empty()&&scene.guestOpacity(player.p,0,scene.camera.eye)==0.f,"same teleport point cannot trap the camera in an avatar");
 tap('M');frame(904);
 MapLayout m;auto positions=locatePlayers(m,m.plot(player.p));
 bool visible=positions.size()==online::capacity;
 for(size_t i=0;i<positions.size();i++){
  auto& a=positions[i];visible&=a.label.w>0;
  for(size_t j=0;j<i;j++)
   visible&=!overlaps(a.label,positions[j].label)&&(a.point-positions[j].point).len()>2*playerSpot;
  for(int j=0;j<nSpots;j++)visible&=(a.point-m.pin(j)).len()>pinHot;
 }
 check(visible,"12 names and marker separation in a crowd");
 tap(VK_ESCAPE);
 for(int j=0;j<online::capacity-1;j++){
  auto pos=point(player.p+V{((j%6)-2.5f)*1.57f,5.5f+2.f*(j/6),0},0.f);
  friends[j].link->send(online::packPose(pos,false));
 }
 check(settle(online::capacity),"full room positions received");
 frame(905);
 check(scene.heads.size()==online::capacity-1,"every peer has an ID");
 tap('T');type(wstring(96,L'好'));frame(906);
 check(compose::chat.value.size()==96&&keys().w==false,"chat length and input gate");
 tap(VK_ESCAPE);
 tap('M');for(int i=0;i<nSpots;i++){press(MapLayout{}.rowAt(i));check(player.last==i&&mode==Mode::Walk,"map remains clickable in full room");tap('M');}
 tap(VK_ESCAPE);
 for(auto& r:friends)r.leave();
 check(wait([]{return room.count()==1;}),"clear all remote players after leave");
 returnTitle();
}

}
