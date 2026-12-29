#pragma once
// Exercise the real event handler without moving the user's desktop cursor.
void testTap(int k){
 SendMessageW(window,WM_KEYDOWN,k,0);SendMessageW(window,WM_KEYUP,k,0);
}
void testClick(hud::Box b){
 auto pt=MAKELPARAM(lroundf(b.cx()*hud::scale),lroundf(b.cy()*hud::scale));
 SendMessageW(window,WM_LBUTTONDOWN,MK_LBUTTON,pt);
 SendMessageW(window,WM_LBUTTONUP,0,pt);
}
void testSetting(hud::Setting row){
 testTap('O');testClick(hud::SettingsLayout{}.setting(row));testTap(VK_ESCAPE);
}
void verifySettingsKeys(){
 auto q=quality;auto current=mode;
 bool wasFull=full,sync=syncOn,perf=showPerf,first=firstPerson,hidden=hideHud,silent=muted;
 float speed=sensitivity.turn;bool cs2=sensitivity.cs2;
 const int oldKeys[]={'P',VK_F11,'T',VK_F8,'G','V','H','N',VK_OEM_MINUS,VK_OEM_PLUS,VK_SUBTRACT,VK_ADD};
 auto unchanged=[&](){
  return current==mode&&quality==q&&full==wasFull&&syncOn==sync&&showPerf==perf&&firstPerson==first&&
         hideHud==hidden&&muted==silent&&sensitivity.turn==speed&&sensitivity.cs2==cs2;
 };
 for(int k:oldKeys){
  bool chat=k=='T'&&online::room.live()&&current==Mode::Walk&&!compose::typing;
  testTap(k);
  check(unchanged(),"former settings key leaves all preferences unchanged");
  if(chat){
   check(compose::typing,"multiplayer T opens chat without toggling sync");
   if(compose::typing)testTap(VK_ESCAPE);
  }
 }
 if(current==Mode::Settings){
  for(int k:{VK_UP,VK_DOWN,VK_LEFT,VK_RIGHT,VK_TAB,VK_HOME,VK_END,VK_RETURN,VK_SPACE}){
   testTap(k);check(unchanged()&&hud::focus<0,"settings ignore keyboard activation and navigation");
  }
 }
}
void controlCheck(){
 ready=true;active=true;firstPerson=true;
 auto downKey=[](int key){SendMessageW(window,WM_KEYDOWN,key,0);};
 auto upKey=[](int key){SendMessageW(window,WM_KEYUP,key,0);};
 auto tap=[&](int key){downKey(key);upKey(key);};
 auto advance=[](int frames){for(int i=0;i<frames;i++)walkTick(1.f/120);};
 player.warp(0);
 V start=player.p;
 downKey('W');advance(120);upKey('W');
 check(player.p.y-start.y>2.1f&&player.p.y-start.y<2.6f,"window W key");
 downKey(VK_SHIFT);downKey('W');advance(120);
 check(player.p.y-start.y>7.8f,"window Shift sprint");
 downKey(VK_SPACE);advance(42);
 check(player.p.z-start.z>.94f&&!player.grounded,"window Space while moving");
 SendMessageW(window,WM_KEYDOWN,VK_SPACE,1L<<30);advance(65);
 check(player.grounded,"holding Space does not repeat in air");
 upKey(VK_SPACE);upKey('W');upKey(VK_SHIFT);
 tap('R');start=player.p;look(850,-90);
 downKey('W');advance(120);upKey('W');
 check(player.p.x>start.x+2.1f&&player.pitch<-.12f,"mouse yaw + pitch and view-relative W");
 int code[]={'A','S','D'};
 for(int i=0;i<3;i++){
  tap('1');start=player.p;downKey(code[i]);advance(120);upKey(code[i]);
  check(dot(player.p-start,face(-Pi*.5f*(i+1)))>2.f,"lateral/backward key input");
 }
 tap('M');check(mode==Mode::Map,"open map");
 auto mapClick=[](int id,bool pin=false){
  render(.01f,true);hud::MapLayout layout;
  auto row=id==nSpots?layout.back():layout.rowAt(id);
  V p=pin?layout.pin(id):V{row.cx(),row.cy()};
  SendMessageW(window,WM_LBUTTONDOWN,MK_LBUTTON,MAKELPARAM(int(p.x*hud::scale),int(p.y*hud::scale)));
 };
 mapClick(5);
 check(mode==Mode::Walk&&player.last==5,"click destination in map");
 for(int i=0;i<nSpots;i++){
  tap(i>=10?VK_F1+i-10:i==9?'0':'1'+i);
  check(player.last==i&&(player.p-spots[i].spawn).len()<.4f,i>=10?"F1-F7 shortcut":"number shortcut");
 }
 for(int i=0;i<nSpots;i++){
  tap('M');mapClick(i);check(mode==Mode::Walk&&player.last==i,"map list destination");
  tap('M');mapClick(i,true);check(mode==Mode::Walk&&player.last==i,"map pin destination");
 }
 tap('M');mapClick(nSpots);check(player.last==nSpots-1&&mode==Mode::Walk,"close map keeps position");
 testSetting(hud::CameraRow);check(!firstPerson,"switch to chase camera");testSetting(hud::CameraRow);
 check(firstPerson,"return to first person");
 tap(VK_ESCAPE);check(mode==Mode::Pause,"open pause menu");
 tap(VK_ESCAPE);check(mode==Mode::Walk,"resume");
 downKey('W');SendMessageW(window,WM_ACTIVATEAPP,FALSE,0);
 check(mode==Mode::Pause&&!keys().w&&!locked,"pause and clear input on focus loss");
 SendMessageW(window,WM_ACTIVATEAPP,TRUE,0);
 tap(VK_ESCAPE);tap('1');
 SendMessageW(window,WM_MOUSEWHEEL,MAKEWPARAM(0,WHEEL_DELTA),0);
 check(fieldOfView==68.f,"wheel zoom");fieldOfView=71.f;
 testSetting(hud::InterfaceRow);check(hideHud,"clean view");testSetting(hud::InterfaceRow);
 {
  Player a=player;a.phase=Tau-.043f;a.zoomRun=.12f;
  Player b=a;b.p.x+=.044f;b.phase=.025f;b.yaw+=.185f;b.zoomRun=.15f;b.grounded=false;
  Player q=betweenTicks(a,b,.5f);
  check(fabsf(q.p.x-a.p.x-.022f)<.0001f && fabsf(q.zoomRun-.135f)<.00001f &&
        fabsf(delta(q.phase,Tau)-.009f)<.0001f && q.yaw==b.yaw && !q.grounded,
        "mid-frame interpolation, immediate view angles and phase wrap");
 }
 testSetting(hud::PerformanceRow);check(showPerf,"frame statistics on");
 for(int j=0;j<100;j++)frameSample(j%10==0?.008f:.0048f);
 check(averageMs>5&&averageMs<5.3f&&fabsf(tailMs-8.f)<.0003f,"frame time and p95 display calculation");
 render(.01f,true);size_t warm=hud::cache.size();
 for(int j=0;j<112;j++)frameSample(.00432f);
 render(.01f,true);check(warm==hud::cache.size(),"frame time digit changes share existing HUD textures");
 testSetting(hud::PerformanceRow);
 check(!showPerf,"frame statistics off");
 verifySettingsKeys();
 if(swapInterval){
  testSetting(hud::SyncRow);check(!syncOn,"disable sync by clicking the menu");
  testSetting(hud::SyncRow);check(syncOn,"restore sync by clicking the menu");
 }
 RECT before{},after{};GetClientRect(window,&before);
 testSetting(hud::WindowRow);
 check(full&&!IsWindowVisible(window)&&(GetWindowLongPtrW(window,GWL_STYLE)&WS_POPUP),"fullscreen menu action on hidden window");
 testSetting(hud::WindowRow);GetClientRect(window,&after);
 check(!full&&!IsWindowVisible(window)&&EqualRect(&before,&after)&&
       (GetWindowLongPtrW(window,GWL_STYLE)&WS_CAPTION),"restore window size and border");

 Quality orig=quality;
 for(int j=0;j<3;j++){
  testSetting(hud::QualityRow);render(.01f,true);
  check(scene.screen.w>0&&scene.screen.h>0&&glGetError()==GL_NO_ERROR,"quality switch and target resolve");
 }
 check(quality==orig,"restore original quality");
 testSetting(hud::SoundRow);check(muted,"mute");testSetting(hud::SoundRow);
 tap('2');downKey('D');advance(96);upKey('D');tap('R');
 check((player.p-spots[1].spawn).len()<.1f,"return to last destination");
 tap('1');
 hud::mouseX=hud::mouseY=-1;
 noticeLeft=0;ready=false;active=false;
 logline("total failures: %d",issues);
}
#include "naiwa_verify.h"
// Both capture paths write the actual, unmodified back buffer.
void sendFrame(vector<u8>& pixels,HANDLE stream){
 glReadBuffer(GL_BACK);glReadPixels(0,0,width,height,GL_BGRA,GL_UNSIGNED_BYTE,pixels.data());
 size_t sent=0;
 while(sent<pixels.size()){
  DWORD n=0;
  if(!WriteFile(stream,pixels.data()+sent,(DWORD)(pixels.size()-sent),&n,nullptr)||!n)fail("Video pipe closed");
  sent+=n;
 }
}
void tour(){
 // Same mesh, camera collision, 120 Hz input and skinning path as normal gameplay.
 // Angles after update move the camera around the subject without steering its feet.
 constexpr int frames=1440;
 vector<unsigned char> pixels(width*height*4);
 HANDLE stream=GetStdHandle(STD_OUTPUT_HANDLE);
 mode=Mode::Walk;hideHud=true;noticeLeft=helpLeft=0;
 fieldOfView=71.f;
 for(int i=0;i<frames;i++){
  Input in{};
  auto reset=[&](bool fps,V p,float face,float dist,float pitch){
   firstPerson=fps;setupActorShot(face,face,dist,pitch,p);
  };
  bool warp=(i==0||i==216||i==324||i==432||i==684||i==900||i==1194);
  float viewYaw=0;
  if(i<216){
   if(warp)reset(false,{.025f,25.68f,.055f},Pi-.24f,2.71f,.119f);
   float u=ease(float(i)/216);
   viewYaw=-1.039f+.924f*u;player.pitch=.161f-.052f*u;player.wantDist=2.84f-.21f*u;
  }else if(i<432){
   float side=i<324?-1.f:1.f;
   if(warp)reset(true,{16.87f*side,-6.054f,.015f},side*.81f,3.4f,.061f);
   float u=float((i-216)%108)/108;
   viewYaw=side*(.697f+.254f*u);player.pitch=.024f+.072f*u;
   player.yaw=side*.846f;in.w=true;
  }else if(i<684){
   if(warp)reset(false,{23.25f,-8.06f,.079f},0,3.685f,.179f);
   float t=(i-432)/60.f;
   player.yaw=-1.386f*ease((t-2.14f)/1.07f);
   in.w=t>.065f;in.sprint=t>.71f;in.jump=i==514;
   viewYaw=player.yaw*.82f;player.pitch=.17f+.12f*ease((t-1.11f)/1.97f);
  }else if(i<900){
   if(warp)reset(true,{-98.49f,75.37f,.072f},Pi*.5f,3.4f,.032f);
   float t=(i-684)/60.f;
   viewYaw=Pi*.5f+.079f*ease(t/2.56f);
   player.pitch=.018f+1.45f*(ease((t-.19f)/1.18f)-ease((t-2.154f)/1.247f));
  }else if(i<1194){
   if(warp)reset(false,{-2.14f,12.88f,.052f},0,3.33f,.084f);
   float t=(i-900)/60.f;
   player.yaw=0;
   in.w=t<4.49f;in.sprint=t>1.16f&&t<4.046f;in.jump=i==1063;
   viewYaw=-.533f-2.38f*ease((t+.19f)/5.1f);
   player.pitch=.175f-.113f*ease(t/2.09f)+.053f*ease((t-3.02f)/1.52f);
   player.wantDist=3.38f-.602f*ease((t-3.59f)/1.2f);
  }else{
   if(warp)reset(false,{-1.2f,32.2f,.04f},Pi-.132f,2.76f,.094f);
   float t=(i-1194)/60.f;
   if(i==1237)player.poseTime=2.64f;
   viewYaw=-.201f+.488f*ease(t/4.1f);
   player.pitch=.095f-.022f*ease(t/4.1f);
  }
  player.update(in,1.f/120);in.jump=false;player.update(in,1.f/120);
  player.yaw=viewYaw;
  render(1.f/60,warp);
  if(i%30==0||warp||i==683||i==1193)logline("%d at %.2f %.2f %.3f vXY %.4f boom %.2f",i,player.p.x,player.p.y,player.p.z,player.vel.xy().len(),player.boom);
  sendFrame(pixels,stream);
 }
 logline("wrote %d frames",frames);
}

// Pairs for the self-contained camera comparison. Distances in metres, angles in degrees.
void photoFrames(){
 firstPerson=true;hideHud=true;helpLeft=0;noticeLeft=0;mode=Mode::Walk;
 auto shot=[](int id,V xyz,float yaw,float pitch,float fov){
  fieldOfView=fov;player=Player{};player.p=xyz;player.renderZ=xyz.z;
  player.yaw=player.facing=yaw*Pi/180.f;player.pitch=pitch*Pi/180.f;
  render(.016f,true);screenshot(id);
 };
 shot(201,{-114.57f,76.42f,12.06f},91.6f,17.4f,68.9f);
 shot(202,{-96.f,75.38f,.079f},90.f,-5.1f,78.f);
 shot(203,{-87.39f,76.17f,.06f},93.f,21.f,72.f);
 shot(204,{-99.25f,75.16f,44.f},0.f,89.95f,42.f);
 shot(205,{98.85f,37.1f,.078f},-87.f,-4.f,70.f);
 shot(206,{17.37f,118.08f,.014f},-67.1f,-7.1f,46.f);
 shot(207,{-69.47f,77.58f,8.14f},120.74f,6.61f,40.61f);
 shot(208,{-47.4f,119.42f,0.f},-120.4f,-13.f,65.f);
 shot(209,{-52.3f,110.24f,0.f},-90.7f,-13.3f,55.f);
 shot(210,{-75.99f,104.7f,8.14f},0.f,1.2f,77.f);
 shot(211,{-2.75f,67.39f,1.127f},-76.f,6.1f,64.f);
 shot(212,{0.f,66.67f,36.f},0.f,89.9f,43.f);
 shot(213,{-21.90f,62.51f,0.f},54.f,-8.f,54.f);
 shot(214,{-5.2f,107.85f,0.f},0.f,-11.5f,51.f);
 shot(215,{-76.2f,110.3f,43.4f},-90.f,89.999f,54.f);
 shot(216,{-95.0f,75.9f,3.5f},-88.f,18.3f,61.6f);
 check(glGetError()==GL_NO_ERROR,"comparison photos");
}

// Capture the same locations each time, including ground views and layout checks.
void reviewFrames(){
 firstPerson=true;hideHud=true;helpLeft=0;noticeLeft=0;mode=Mode::Walk;
 auto shot=[](int id,V xyz,float yaw,float pitch,float fov){
  fieldOfView=fov;player=Player{};player.p=xyz;
  player.renderZ=xyz.z;
  player.yaw=player.facing=yaw*Pi/180.f;player.pitch=pitch*Pi/180.f;
  render(.016f,true);screenshot(id);
 };
 shot(15,{-88.0f,222.7f,.11f},0,-7,51);
 shot(16,{1.26f,55.05f,.054f},-3,-11,52);
 shot(17,{25.34f,5.71f,0},73,2,61);
 shot(18,{0,-23,41},0,24,47);
 shot(19,{-88,225.85f,46},0,89.96f,46);
 shot(20,{0,27.3f,18},0,21,56);
 shot(21,{-14,60.14f,0},42,-8,61);
 shot(22,{0,61.22f,.054f},0,-12,59);
 shot(23,{-8,248.15f,47},0,89.96f,46);
 shot(24,{.01f,168,305},0,89.99f,71);
 shot(25,{.015f,32,100},0,89.95f,58);
 shot(26,{24.06f,2.29f,0},29,1,57);
 shot(27,{-134,200.8f,34},62,27,61);
 shot(28,{.05f,90,61.4f},0,47,61);
 shot(29,{0,66.8f,1.127f},0,-18,63);
 shot(30,{0,7.4f,.01f},0,-6.05f,38);
 shot(31,{-108.7f,225.85f,.095f},90,-4,54);
 shot(32,{21.615f,48.471f,.167f},-27,-6,49);
 shot(34,{20.1f,5.74f,.01f},57.5f,-1,64);
 shot(35,{20.1f,7.09f,.01f},69.1f,-1,65);
 shot(36,{0,-46,48},0,22,50);
 shot(37,{0,37.3f,26.7f},0,30.4f,57);
 shot(38,{-93.5f,221.83f,.094f},14,-12,60);
 shot(39,{0,49,4.21f},0,2,46);
 shot(40,{-91.8f,221.49f,.1f},18,-9,54);
 shot(41,{-89.97f,220.983f,.094f},7.2f,-8,58);
 shot(42,{2.8f,52.55f,.054f},-9,-9.8f,58);
 shot(43,{-20.84f,59.32f,.01f},55,-4.1f,52);
 shot(44,{-111.219f,218.998f,6.56f},68,11,59);
 shot(45,{19.24f,6.67f,.03f},65,-1,70);
 fieldOfView=71;hideHud=false;
}
