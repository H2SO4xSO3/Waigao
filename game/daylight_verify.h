#pragma once
// Same cameras and the same game renderer for every point in the cycle.
// No GUI overlays or post-capture adjustments.
struct LightShot {V eye,aim;float fov;};
constexpr LightShot lightShots[]={
 {{-.61f,-44.3f,1.72f},{0,18.5f,6.12f},33.3f}, // across Shangmao Road
 {{-1.8f,8.63f,1.72f},{0,71,11.32f},48.f},
 {{0,59.86f,1.64f},{0,72.5f,4.42f},44.f},
 {{36.8f,60.27f,1.64f},{8.22f,66.791f,5.05f},47.f},
 {{-28.97f,60.31f,1.67f},{-53.91f,53.82f,4.37f},56.f},
 {{-115.695f,76.5f,13.7f},{-98.f,76.3f,5.f},54.f},
 {{-107.2f,225.53f,1.63f},{-85.f,226.f,6.4f},59.f},
 {{135.68f,237.7f,1.68f},{122,312.4f,9.68f},57.f},
 {{-.1f,-12.06f,1.676f},{0,2.55f,2.68f},55.f},
 {{14.4f,70.2f,19.13f},{-3.3f,19.48f,0.5f},60.f},
 {{3.3f,38.1f,1.66f},{-45.f,33.21f,7.5f},54.f},
 {{-3.31f,-34.4f,1.6f},{4.9f,.7f,4.56f},48.f},
 {{32.2f,57.16f,1.62f},{0,73.12f,7.92f},43.f},
 {{0,62.65f,2.12f},{0,72.43f,4.74f},54.f}
};
void lightShot(LightShot shot,float shift=0){
 V f=(shot.aim-shot.eye).unit(),r=cross(f,up).unit();
 player.p=shot.eye-up*1.68f;player.pitch=0;
 scene.draw(width,height,{shot.eye,f,r,1.f/tanf(shot.fov*Pi/360),0,false},0,shift);
}
constexpr LightShot gateView={{-1.41f,-38.1f,1.824f},{-.86f,0,3.773f},43.88f};
constexpr LightShot sunView={{114.f,261.f,1.92f},{44.f,252.51f,14.65f},53.61f};
constexpr LightShot galleryView={{44.53f,93.35f,5.929f},{65.4f,93.35f,5.54f},62.92f};
void referenceViews(){
 firstPerson=true;mode=Mode::Walk;hideHud=true;
 auto capture=[](int id,int at,LightShot view){
  campusTime.set(at);lightShot(view);screenshot(id);
 };
 capture(810,570,{{-.163f,59.336f,1.818f},{0,72.412f,4.378f},53.8f});
 capture(811,1060,{{39.82f,60.712f,1.628f},{8.22f,65.68f,6.17f},45.05f});
 capture(812,1260,gateView);
 capture(813,1260,{{-1.477f,-36.877f,2.235f},{-1.248f,0,3.979f},44.f});
 capture(814,1260,{{-2.287f,-37.642f,2.181f},{-1.916f,0,3.829f},42.24f});
 capture(815,1060,lightShots[3]);
 capture(816,644,{{.221f,60.33f,1.646f},{0,72.412f,4.461f},54.75f});
 check(glGetError()==GL_NO_ERROR,"4:3 photo layouts");
}
void daylightCheck(){
 firstPerson=true;mode=Mode::Walk;hideHud=true;
 CampusClock t;
 check(t.display()==L"09:30"&&t.period()==24&&!t.paused,"clock defaults");
 t.set(-1);check(t.display()==L"23:59","clock decrements across midnight");
 t.advance(1.25);check(t.display()==L"00:00"&&fabs(t.minute-.25)<.00001,"wrap retains fractional campus minutes");
 t.toggle();double held=t.minute;t.advance(48.1);
 check(t.minute==held,"time pause");
 t.toggle();
 for(int rate:{0,1,2}){
  t.rate=rate;t.set(1);t.advance(60.*t.period());
  check(t.minute==1.,"full clock cycle");
 }
 t.set(360);V sunrise=t.solar();t.set(1080);V sunset=t.solar();
 check(sunrise.x>.999f&&sunset.x<-.999f,"sun moves east to west");
 unsigned before=scene.shadowPasses;
 campusTime.set(585);lightShot(lightShots[1]);unsigned after=scene.shadowPasses;
 check(after==before+2,"manual time change refreshes both shadow tiles");
 campusTime.set(585);lightShot(lightShots[1]);
 check(after==scene.shadowPasses,"same time and position reuse both shadow tiles");
 check(scene.lamps.count>0&&scene.halo.w>0,"electric lights and bloom ready");
 for(int i=0;i<5;i++){
  int at[]={570,380,720,1060,1260};
  campusTime.set(at[i]);
  for(int j=0;j<int(sizeof(lightShots)/sizeof(*lightShots));j++){
   lightShot(lightShots[j]);screenshot(700+20*i+j);
  }
  check(glGetError()==GL_NO_ERROR,"time-of-day render and readback");
 }
 auto sample=[](int at,const LightShot& view){
  campusTime.set(at);lightShot(view);
  vector<u8> frame(width*height*4);
  glReadBuffer(GL_BACK);
  glReadPixels(0,0,width,height,GL_RGBA,GL_UNSIGNED_BYTE,frame.data());
  return frame;
 };
 auto delta=[](const vector<u8>& a,const vector<u8>& b){
  double total=0;
  for(size_t i=0;i<a.size();i+=4)total+=abs(int(a[i+1])-int(b[i+1]));
  return total*4/a.size();
 };
 auto mean=[](const vector<u8>& a,int y0,int y1){
  double total=0;
  for(int i=width*y0;i<width*y1;i++)total+=a[i*4+1];
  return total/(width*(y1-y0));
 };
 auto day=sample(720,gateView),night=sample(1260,gateView);
 float dv=float(mean(day,0,height)),nv=float(mean(night,0,height));
 float plaza=float(mean(night,height/4,height*3/8)),sky=float(mean(night,height*7/8,height));
 logline("gate green channel /255 day %.2f night %.2f lit plaza %.2f night sky %.2f",dv,nv,plaza,sky);
 check(dv>nv+37&&plaza>sky+33,"day, night and illuminated forecourt contrast");
 campusTime.toggle();campusTime.advance(64.);
 lightShot(gateView);
 vector<u8> frozen(night.size());
 glReadPixels(0,0,width,height,GL_RGBA,GL_UNSIGNED_BYTE,frozen.data());
 check(campusTime.value()==1260&&delta(frozen,night)<.05,"paused light and pixel stability");
 campusTime.toggle();
 auto midnight=sample(0,lightShots[6]);
 auto previous=sample(1439,lightShots[6]);
 check(delta(midnight,previous)<3.,"midnight image continuity");
 auto dusk=sample(1080,lightShots[3]);
 auto twilight=sample(1081,lightShots[3]);
 check(delta(dusk,twilight)<7.,"dusk crossing continuity");
 campusTime.set(1020);lightShot(sunView);screenshot(796);
 campusTime.set(1060);lightShot(sunView);screenshot(797);
 campusTime.set(570);lightShot(galleryView);screenshot(798);
 campusTime.set(1260);lightShot(galleryView);screenshot(799);
 campusTime.set(1260);firstPerson=false;
 setupActorShot(0,Pi,2.77f,.083f,{6.81f,24.43f,.056f});render(0,true);screenshot(795);
 check(glGetError()==GL_NO_ERROR,"character night portrait");
}

// Record in-game time lapses and real input. The script never moves the
// desktop cursor and sends only the untouched game back buffer to FFmpeg.
void daylightMovie(){
 ready=active=true;muted=true;firstPerson=true;hideHud=true;
 changeMode(Mode::Walk);helpLeft=noticeLeft=0;
 vector<u8> pixels(4*width*height);
 HANDLE stream=GetStdHandle(STD_OUTPUT_HANDLE);
 int count=0;
 auto send=[&](){sendFrame(pixels,stream);count++;};
 auto clip=[&](int frames,int start,int end,LightShot a,LightShot b){
  for(int f=0;f<frames;f++){
   float u=float(f)/(frames-1),s=ease(u);
   campusTime.minute=mix(float(start),float(end),s);
   player.clock+=1.f/60;
   lightShot({mix(a.eye,b.eye,u),mix(a.aim,b.aim,u),mix(a.fov,b.fov,s)});
   send();
  }
  check(glGetError()==GL_NO_ERROR,"daylight movie shot");
 };
 clip(330,316,624,
      {{-3.921f,-42.29f,2.047f},{-1.226f,0,4.277f},36.64f},
      {{-1.827f,-39.64f,2.101f},{-.474f,0,4.136f},34.273f});
 clip(210,625,694,
      {{-3.29f,55.731f,1.67f},{-.738f,72.483f,4.617f},48.f},
      {{.482f,60.456f,1.743f},{.169f,72.483f,4.371f},46.f});
 clip(210,611,955,galleryView,
      {{49.06f,93.334f,5.929f},{66.25f,93.046f,5.54f},61.f});
 clip(240,997,1073,
      {{120.f,266.f,1.781f},{44.f,252.51f,14.65f},57.f},sunView);
 clip(240,1046,1102,
      {{39.828f,60.71f,1.664f},{8.012f,66.23f,5.166f},47.f},
      {{33.306f,60.573f,1.664f},{7.417f,68.739f,5.249f},47.f});
 clip(180,1132,1240,{{-.61f,-40.1f,2.09f},{0,0,4.036f},34.44f},
      {{-1.67f,-38.41f,2.246f},{-.046f,0,4.146f},33.14f});
 player.warp(0);player.pitch=-.128f;fieldOfView=52.f;
 hideHud=false;campusTime.set(570);hud::viewport(width,height);
 hud::TimeLayout dial;
 auto hover=[](hud::Box b){
  SendMessageW(window,WM_MOUSEMOVE,0,MAKELPARAM(lroundf(b.cx()*hud::scale),lroundf(b.cy()*hud::scale)));
 };
 for(int i=0;i<540;i++){
  switch(i){
   case 0:testTap('O');break;
   case 24:hover(hud::SettingsLayout{}.setting(hud::TimeRow));break;
   case 66:testClick(hud::SettingsLayout{}.setting(hud::TimeRow));break;
   case 96:hover(dial.preset(0));break;
   case 111:testClick(dial.preset(0));break;
   case 242:testClick(dial.preset(2));break;
   case 296:hover(dial.toggle());break;
   case 310:testClick(dial.toggle());break;
   case 345:hover(dial.preset(3));break;
   case 372:testClick(dial.preset(3));break;
   case 430:testTap('O');break;
   case 441:SendMessageW(window,WM_KEYDOWN,'W',0);break;
   case 537:SendMessageW(window,WM_KEYUP,'W',0);break;
  }
  if(i>=152&&i<=240){
   auto rail=dial.rail();
   float f=mix(380.f,1060.f,ease((i-152)/88.f))/(CampusClock::day-1);
   auto point=MAKELPARAM(lroundf((rail.x+rail.w*f)*hud::scale),lroundf(rail.cy()*hud::scale));
   SendMessageW(window,i==152?WM_LBUTTONDOWN:i==240?WM_LBUTTONUP:WM_MOUSEMOVE,i==240?0:MK_LBUTTON,point);
  }
  if(mode==Mode::Walk){walkTick(1.f/120);walkTick(1.f/120);}
  else menuTick(1.f/60);
  render(mode==Mode::Walk?1.f/60:0,snapNext);snapNext=false;send();
 }
 check(count==1950&&glGetError()==GL_NO_ERROR,"32.5 seconds of native gameplay");
 check(mode==Mode::Walk&&campusTime.paused&&campusTime.minute==1260.,
       "selecting night while paused retains exactly 21:00 after returning to walk");
 ready=active=false;
}
