#pragma once
// Capture the native title flow and a real loopback session on an empty QA host.
// Each friend connects independently and chats over WebSocket.
namespace nettest {
void movie(){
 begin();size(1600,900);
 auto host=online::localHost.here;
 check(host.local,"movie requires a local QA server");if(!host.local)return;
 HANDLE stream=GetStdHandle(STD_OUTPUT_HANDLE);
 vector<u8> pixels(width*height*4);
 std::array<online::Room,4> group;
 const wchar_t* names[]={L"阿树",L"云朵",L"小夏",L"青柠"};
 const int skins[]={0,1,2,4};
 auto pump=[&](){
  pollOnline();
  for(auto& r:group)r.poll();
 };
 auto activeGroup=[&](){
  if(!room.live()||room.count()!=5)return false;
  for(auto& r:group)if(!r.live()||!room.people[r.me].visible)return false;
  return true;
 };
 auto groupPlace=[&](bool line){
  for(int j=0;j<4;j++){
   Player peer{};peer.warp(0);
   float dx=(j-1.5f)*(line?1.65f:1.52f),dist=line?0.f:3.85f;
   if(line){peer.p=player.p;peer.yaw=player.yaw;dx=(j-2.f+(j>=2))*1.65f;}
   peer.p=peer.p+right(peer.yaw)*dx+face(peer.yaw)*dist;
   peer.p.z=peer.renderZ=terrain.floorZ(peer.p,peer.p.z+.3f);
   peer.facing=peer.yaw=peer.yaw+Pi+atan2f(dx,line?7.75f:dist);
   group[j].link->send(online::packPose(peer,false));
  }
 };
 auto settle=[&](){
  double until=now()+.45;
  while(now()<until){pump();Sleep(5);}
 };
 auto synced=[&](){
  double end=now()+10;
  while(now()<end&&!activeGroup()){pump();Sleep(6);}
  if(!activeGroup())return false;
  settle();return true;
 };
 constexpr float dt=1.f/60;
 for(int i=0;i<1440;i++){
  switch(i){
   case 90:press({W*.5f,H*startY,unit,unit});break;
   case 133:tap(VK_DOWN);break;
   case 178:tap(VK_RETURN);break;
   case 208:type(L"林");break;
   case 220:type(L"小");break;
   case 235:type(L"满");break;
   case 274:tap(VK_RETURN);break;
   case 314:case 410:case 506:case 602:tap(VK_RIGHT);break;
   case 701:tap(VK_LEFT);break;
   case 747:tap(VK_RETURN);break;
   case 829:{
    press(SetupLayout{}.choice(0));
    if(!wait([]{return room.live();})||room.me!=1){check(false,"empty host required");return;}
    for(int j=0;j<4;j++){
     group[j].join(host,names[j],skins[j]);
     if(!wait([&]{return group[j].live();},5,&group[j])){check(false,"join preview party");return;}
    }
    groupPlace(false);
    if(!synced()){check(false,"all members must be present");return;}
    break;
   }
   case 864:group[2].chat(L"一起去田径场吗？");settle();break;
   case 909:tap('T');break;
   case 926:type(L"好");break;
   case 935:type(L"呀，");break;
   case 948:type(L"先");break;
   case 957:type(L"合");break;
   case 964:type(L"张");break;
   case 974:type(L"影！");break;
   case 1008:tap(VK_RETURN);settle();break;
   case 1047:tap('M');break;
   case 1147:tap(VK_ESCAPE);tap(VK_ESCAPE);break;
   case 1233:{
    tap(VK_ESCAPE);firstPerson=false;
    // Photograph the group in the open square, clear of the perimeter wall.
    player.facing=Pi;player.yaw=0;
    player.p={5.8f,9.7f,.09f};
    player.p.z=player.groundZ=player.renderZ=terrain.floorZ(player.p,.35f);
    groupPlace(true);settle();
    break;
   }
  }
  pump();
  if(i>=829&&!activeGroup()){check(false,"party stayed connected during capture");return;}
  if(mode!=Mode::Walk)clockUI+=dt;
  if(i>=1233){
   V f=face(player.yaw);
   float elapsed=(i-1233.f)/206;
   auto eye=player.p+up*(.945f+.043f*(1-elapsed))-f*(8.35f-.49f*ease(elapsed));
   scene.draw(width,height,{eye,f,right(player.yaw),3.08f,1.f});
   // Keep the final portrait free of overlays.
  }else{
   if(mode==Mode::Walk){walkTick(dt*.5f);walkTick(dt*.5f);}
   render(mode==Mode::Walk?dt:0,true);
  }
  sendFrame(pixels,stream);
 }
 check(activeGroup()&&scene.heads.size()==5&&glGetError()==GL_NO_ERROR,"party preview five avatars and tags");
 for(auto& r:group)r.leave();
 room.leave();
}
}
