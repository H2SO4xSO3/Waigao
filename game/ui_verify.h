#pragma once
// Run against the packed game with --test --ui, without activating the window.
void uiCheck(){
 using namespace hud;
 ready=active=true;
 auto tap=[](int k){
  SendMessageW(window,WM_KEYDOWN,k,0);SendMessageW(window,WM_KEYUP,k,0);
 };
 auto point=[](V p){return MAKELPARAM(lroundf(p.x*hud::scale),lroundf(p.y*hud::scale));};
 auto press=[](Box r){hud::viewport(width,height);testClick(r);};
 auto frame=[](int id){
  render(.016f,true);screenshot(id);
  check(glGetError()==GL_NO_ERROR,"UI frame GL state");
 };
 auto resize=[](int w,int h){
  RECT rc{0,0,w,h};SetWindowLongPtrW(window,GWL_STYLE,WS_POPUP);
  SetWindowPos(window,nullptr,0,0,rc.right-rc.left,rc.bottom-rc.top,SWP_NOACTIVATE|SWP_NOZORDER|SWP_NOMOVE|SWP_FRAMECHANGED);
  GetClientRect(window,&rc);width=rc.right;height=rc.bottom;
  hud::viewport(width,height);logline("UI viewport %d x %d at %.4f",width,height,hud::scale);
  check(width==w&&height==h,"requested framebuffer dimensions");
 };
 int index=300;
 for(auto size:{std::pair{1600,900},std::pair{800,460},std::pair{900,1440},
                std::pair{2560,1440},std::pair{1920,720},std::pair{1024,768}}){
  changeMode(Mode::Entry);cover=0;clockUI=0;player.warp(0);firstPerson=true;
  resize(size.first,size.second);
  V saved=player.p;
  frame(index);check(mode==Mode::Entry&&!locked&&firstPerson&&(player.p-saved).len()==0,"menu preview preserves player and camera");
  if(index==300){clockUI=3.6f;frame(315);clockUI=0;}
  auto leftClick=[&](float x,float y){
   auto pos=point({x,y});
   SendMessageW(window,WM_LBUTTONDOWN,MK_LBUTTON,pos);
   SendMessageW(window,WM_LBUTTONUP,0,pos);
  };
  leftClick(W*.5f,H*startY);
  check(mode==Mode::Choice,"click start text shows mode");press(SetupLayout{}.choice(0));
  check(mode==Mode::Walk&&player.last==0,"click single player");
  changeMode(Mode::Entry);leftClick(W*.08f,H*.14f);
  check(mode==Mode::Choice,"click empty part of opening screen");tap(VK_ESCAPE);check(mode==Mode::Entry,"back from mode choice");
  changeMode(Mode::Entry);tap(VK_RIGHT);
  check(cover==1&&mode==Mode::Entry,"keyboard selects courtyard");
  if(index==300)frame(310);
  tap(VK_RIGHT);check(cover==2,"keyboard cycles starting point");
  if(index==300)frame(311);
  tap(VK_RETURN);tap(VK_RETURN);check(mode==Mode::Walk&&player.last==6,"Enter at stadium");
  changeMode(Mode::Entry);tap(VK_RIGHT);
  tap('M');check(mode==Mode::Map&&parent==Mode::Entry,"title map shortcut");
  tap(VK_RIGHT);tap(VK_DOWN);tap(VK_DOWN);frame(index+1);
  MapLayout map;
  bool valid=true;
  for(int i=0;i<nSpots;i++){
   auto a=map.pin(i);auto r=map.rowAt(i);
   valid&=map.chart.grow(-pinHit).contains(a.x,a.y)&&map.target(a.x,a.y)==i&&map.target(r.cx(),r.cy())==i;
   for(int j=0;j<i;j++)valid&=(map.pin(j)-a).len()>=pinHit*2;
  }
  check(valid,"all 17 map pins and labels are separate and clickable");
  auto limit=map.chart.grow(-marker-bold);
  auto south=map.plot({-152.3f,-65.15f}),north=map.plot({152.3f,375.f});
  check(limit.contains(south.x,south.y)&&limit.contains(north.x,north.y),"player disk fits across navigable map");
  press(map.back());check(mode==Mode::Entry,"map returns to title");
  verifySettingsKeys();
  tap('O');check(mode==Mode::Settings,"settings shortcut");
  verifySettingsKeys();frame(index+2);
  SettingsLayout opts;
  press(opts.setting(TimeRow));
  check(mode==Mode::Time&&onCover()&&!campusTime.paused,"time dock preserves title preview");
  TimeLayout dial;
  double previewStart=campusTime.minute;
  for(int step=0;step<35;step++)menuTick(1.f/35);
  check(fabs(campusTime.minute-previewStart-1.)<.00001,"clock runs on the time page");
  campusTime.set(570);
  auto track=dial.rail();
  check(dial.page.y>0&&dial.page.bottom()<=H&&dial.page.x>0&&dial.page.end()<=W&&
        dial.rate().end()<dial.toggle().x&&dial.toggle().end()<dial.back().x&&
        dial.adjust(false).end()<track.x&&track.end()<dial.adjust(true).x&&
        track.bottom()<dial.preset(0).y&&dial.preset(3).end()<dial.page.end(),"time dock fits viewport");
  press(dial.rate());check(campusTime.period()==60,"one-hour cycle");
  press(dial.rate());check(campusTime.period()==6,"fast six-minute cycle");
  press(dial.rate());check(campusTime.period()==24,"restore 24-minute cycle");
  press(dial.toggle());menuTick(.5f);
  check(campusTime.paused&&campusTime.minute==570.,"time freeze by pointer");
  for(int i=0;i<4;i++){
   press(dial.preset(i));
   check(campusTime.value()==CampusClock::presets[i]&&campusTime.paused,"preset keeps pause");
  }
  frame(index+7);
  auto timeDrag=[&](UINT msg,float fraction){
   SendMessageW(window,msg,msg==WM_LBUTTONUP?0:MK_LBUTTON,point({track.x+track.w*fraction,track.cy()}));
  };
  timeDrag(WM_LBUTTONDOWN,.5f);
  check(draggingTime&&abs(campusTime.value()-720)<=3,"time scrub");
  timeDrag(WM_MOUSEMOVE,-.5f);check(campusTime.value()==0,"midnight clamp");
  timeDrag(WM_LBUTTONUP,1.7f);
  check(!dragging()&&campusTime.display()==L"23:59","last minute clamp and release");
  press(dial.adjust(true));check(campusTime.display()==L"00:00","plus wraps");
  press(dial.adjust(false));check(campusTime.display()==L"23:59","minus wraps");
  timeDrag(WM_LBUTTONDOWN,.76f);SendMessageW(window,WM_CAPTURECHANGED,0,0);
  check(!dragging(),"capture loss releases time slider");
  timeDrag(WM_LBUTTONDOWN,.37f);SendMessageW(window,WM_ACTIVATEAPP,FALSE,0);
  check(!dragging()&&mode==Mode::Time,"focus loss releases time slider");
  SendMessageW(window,WM_ACTIVATEAPP,TRUE,0);
  press(dial.preset(2));frame(index+8);
  press(dial.back());check(mode==Mode::Settings,"back from time dock");
  press(opts.setting(TimeRow));tap(VK_ESCAPE);check(mode==Mode::Settings,"Esc returns one level");
  press(opts.setting(TimeRow));timeDrag(WM_LBUTTONDOWN,.38f);tap('O');
  check(mode==Mode::Entry&&!dragging()&&campusTime.paused,"O returns to title and releases time slider");
  tap('O');press(opts.setting(TimeRow));press(dial.toggle());tap(VK_ESCAPE);
  check(!campusTime.paused,"resume time");campusTime.set(570);
  menuTick(1.f);check(campusTime.minute==570.,"other menus keep the clock still");
  press(opts.setting(TimeRow));timeDrag(WM_LBUTTONDOWN,.31f);
  double heldMinute=campusTime.minute;menuTick(.35f);
  check(draggingTime&&campusTime.minute==heldMinute,"dragging holds the live clock");
  timeDrag(WM_LBUTTONUP,.31f);tap(VK_ESCAPE);campusTime.set(570);
  auto q=quality;press(opts.setting(QualityRow));check(q!=quality,"quality button");
  verifySettingsKeys();
  press(opts.setting(QualityRow));press(opts.setting(QualityRow));check(q==quality,"quality round trip");
  press(opts.setting(PerformanceRow));check(showPerf,"enable frame timings");
  press(opts.setting(CameraRow));check(!firstPerson,"camera preference");
  press(opts.setting(InterfaceRow));check(hideHud&&showPerf,"HUD and frame timing controls are independent");
  press(opts.setting(SoundRow));check(muted,"mute button");
  verifySettingsKeys();
  press(opts.setting(PerformanceRow));press(opts.setting(CameraRow));
  press(opts.setting(InterfaceRow));press(opts.setting(SoundRow));
  check(!muted&&!hideHud&&firstPerson&&!showPerf,"restore preferences via mouse only");
  auto rail=opts.rail(),panel=opts.mousePanel();
  check(panel.y>opts.setting(SoundRow).bottom()&&panel.bottom()<opts.page.bottom()&&
        panel.cx()<opts.reset().x&&opts.adjust(true).end()<opts.number().x&&
        opts.number().end()<panel.end()&&rail.w>0,"sensitivity controls fit the settings page");
  check(sensitivity.turn==MouseSensitivity::original&&sensitivity.display()==L"1.514","initial mouse speed and displayed value are unchanged");
  int original=sensitivity.milli();
  leftClick(rail.x+rail.w*sensitivity.fraction()+thumbR*.6f,rail.cy());
  check(sensitivity.turn==MouseSensitivity::original,"grabbing the thumb does not jump or round the speed");
  press(opts.adjust(false));check(sensitivity.milli()==original-1,"decrease by one thousandth");
  press(opts.adjust(true));check(sensitivity.milli()==original,"increase by one thousandth");
  press(opts.reset());check(sensitivity.turn==MouseSensitivity::original,"restore exact default");
  auto drag=[&](UINT msg,float f,float dy=0){
   SendMessageW(window,msg,msg==WM_LBUTTONUP?0:MK_LBUTTON,point({rail.x+f*rail.w,rail.cy()+dy}));
  };
  drag(WM_LBUTTONDOWN,.25f);
  check(draggingSensitivity&&sensitivity.milli()>580&&sensitivity.milli()<670,"click track to set speed");
  drag(WM_MOUSEMOVE,.72f);
  check(draggingSensitivity&&sensitivity.milli()>5100,"drag updates continuously");
  if(index==300)frame(316);
  drag(WM_MOUSEMOVE,-2.f,2*hit);check(sensitivity.milli()==sensitivity.minimum(),"drag past left edge clamps");
  drag(WM_LBUTTONUP,3.f,-2*hit);
  check(!draggingSensitivity&&sensitivity.milli()==sensitivity.maximum(),"release beyond right edge clamps and ends drag");
  press(opts.adjust(true));check(sensitivity.milli()==sensitivity.maximum(),"upper endpoint is stable");
  drag(WM_LBUTTONDOWN,.5f);SendMessageW(window,WM_CAPTURECHANGED,0,0);
  auto stopped=sensitivity.turn;drag(WM_MOUSEMOVE,.3f);
  check(!draggingSensitivity&&sensitivity.turn==stopped,"lost mouse capture cancels drag");
  drag(WM_LBUTTONDOWN,.5f);SendMessageW(window,WM_ACTIVATEAPP,FALSE,0);
  check(!draggingSensitivity&&mode==Mode::Settings,"switching away releases slider");
  SendMessageW(window,WM_ACTIVATEAPP,TRUE,0);
  auto enter=[&](const wchar_t* value){
   press(opts.number());
   for(auto p=value;*p;p++)SendMessageW(window,WM_CHAR,*p,0);
  };
  float lastFraction=sensitivity.fraction();
  enter(L"0.350");
  check(sensitivity.fraction()<lastFraction&&sensitivity.turn==stopped,"valid draft previews the track without committing");
  check(sensitivity.editing&&sensitivity.parsed()==350,"decimal input replaces selected value");
  if(index==300)frame(317);
  tap(VK_RETURN);
  check(!sensitivity.editing&&sensitivity.display()==L"0.350","Enter confirms the decimal");
  float rate=sensitivity.turn;
  // Both former selector positions must now be empty, including their hit targets.
  for(float dx:{252.f,338.f}){
   leftClick(panel.x+dx,opts.reset().cy());
   check(hover==-1&&!sensitivity.editing&&sensitivity.turn==rate&&sensitivity.display()==L"0.350",
         "blank sensitivity header does not respond to clicks");
  }
  press(opts.number());tap(VK_RETURN);
  check(sensitivity.turn==rate,"confirming an unchanged rounded value keeps the turn rate");
  enter(L"0");tap(VK_RETURN);
  check(sensitivity.editing&&sensitivity.turn==rate,"zero is rejected");
  tap(VK_ESCAPE);check(!sensitivity.editing&&mode==Mode::Settings&&sensitivity.turn==rate,"Esc cancels editing only");
  enter(L"1,25");leftClick(panel.cx(),panel.y+pen);
  check(sensitivity.milli()==1250&&!sensitivity.editing,"decimal comma and click-away commit");
  enter(L"99");tap(VK_RETURN);check(sensitivity.editing&&sensitivity.milli()==1250,"out-of-range input rejected");
  tap(VK_ESCAPE);
  enter(L"1.9999");tap(VK_RETURN);check(sensitivity.editing&&sensitivity.milli()==1250,"excess precision rejected");
  tap(VK_ESCAPE);
  press(opts.number());compose::testClipboard=L"  1.100 ";
  SendMessageW(window,WM_KEYDOWN,VK_CONTROL,0);tap('V');SendMessageW(window,WM_KEYUP,VK_CONTROL,0);
  compose::testClipboard.clear();tap(VK_RETURN);
  check(sensitivity.milli()==1100&&firstPerson,"paste into the numeric field without triggering camera");
  check(sensitivity.display()==L"1.100","pasted decimal retains all three places");
  verifySettingsKeys();
  drag(WM_LBUTTONDOWN,.45f);tap(VK_ESCAPE);
  check(mode==Mode::Entry&&!draggingSensitivity,"leaving settings releases slider capture");
  tap('O');press(opts.reset());tap('O');
  check(mode==Mode::Entry&&sensitivity.turn==MouseSensitivity::original,"settings return to start");
  tap('I');frame(index+3);check(mode==Mode::Guide,"open controls by keyboard");
  tap(VK_ESCAPE);tap(VK_RETURN);tap(VK_RETURN);
  check(mode==Mode::Walk&&player.last==0&&!hideHud&&!showPerf,"title enters plaza");
  verifySettingsKeys();
  frame(index+4);
  tap('O');press(opts.setting(TimeRow));press(dial.preset(3));press(dial.toggle());
  tap('O');
  auto savedPosition=player;
  SendMessageW(window,WM_KEYDOWN,'W',0);
  for(int i=0;i<120;i++)walkTick(1.f/120);
  SendMessageW(window,WM_KEYUP,'W',0);
  check((player.p-savedPosition.p).len()>1&&campusTime.minute==1260.&&mode==Mode::Walk,"walk while night is frozen");
  frame(index+9);tap('O');press(opts.setting(TimeRow));press(dial.toggle());tap('O');
  for(int i=0;i<120;i++)walkTick(1.f/120);
  check(campusTime.display()==L"21:01","restored running time advances during gameplay");
  tap('2');check(campusTime.display()==L"21:01","teleport does not change time");
  player=savedPosition;noticeLeft=0;campusTime.set(570);
  for(auto sample:{std::pair{L".35",24.5f},std::pair{L"1.25",87.5f}}){
   tap('O');enter(sample.first);tap(VK_RETURN);tap(VK_ESCAPE);
   auto savedPlayer=player;
   player.yaw=0;player.pitch=0;look(1000,-500);
   float expected=sample.second*Pi/180.f;
   check(fabsf(player.yaw-expected)<.000001f&&fabsf(player.pitch+.5f*expected)<.000001f,
         "raw counts preserve yaw and pitch for numeric sensitivity");
   player=savedPlayer;
  }
  tap('O');press(opts.reset());tap(VK_ESCAPE);
  helpLeft=0;testSetting(PerformanceRow);for(int i=0;i<150;i++)frameSample(.0053f);
  tap('C');frame(index+5);tap('O');
  check(photo.active&&cameraPreference(),"settings keep the preferred camera during front view");
  tap(VK_ESCAPE);tap('C');testSetting(PerformanceRow);
  tap(VK_ESCAPE);verifySettingsKeys();frame(index+6);
  MenuLayout menu;
  auto move=[&](float x,float y){
   SendMessageW(window,WM_MOUSEMOVE,0,point({x,y}));render(0,true);
  };
  // Sample actual button fills, not just the hit test. The former false highlight
  // was drawn even when hover was -1.
  auto highlightMask=[&](){
   int mask=0;glReadBuffer(GL_BACK);
   for(int j=0;j<pauseItems();j++){
    Box b=menu.buttonAt(j);
    u8 rgb[4]={};
    glReadPixels(int((b.x+gap)*scale),height-1-int(b.cy()*scale),1,1,GL_RGBA,GL_UNSIGNED_BYTE,rgb);
    if(rgb[0]<200)mask|=1<<j;
   }
   return mask;
  };
  check(highlightMask()==0&&hover==-1,"pause opens with no highlighted button");
  for(int j=0;j<pauseItems();j++){
   Box b=menu.buttonAt(j);move(b.cx(),b.cy());
   check(hover==j&&highlightMask()==(1<<j),"pointer highlights only the hovered button");
   if(j==3&&index==300)frame(313);
   move(b.cx(),b.bottom()+(partyStep-row)*.5f);
   check(hover==-1&&highlightMask()==0,"moving through row gap clears every highlight");
   if(j==3&&index==300)frame(314);
  }
  leftClick(W-edge,edge);check(mode==Mode::Pause,"blank pause click has no effect");
  auto row=menu.buttonAt(2);move(row.cx(),row.cy());
  SendMessageW(window,WM_MOUSELEAVE,0,0);render(0,true);
  check(hover<0&&highlightMask()==0,"leaving the window clears the highlight");
  tap(VK_DOWN);render(0,true);check(highlightMask()==1,"explicit keyboard focus");
  move(W-edge,edge);check(highlightMask()==0,"pointer in empty area clears keyboard focus");
  press(menu.buttonAt(1));check(mode==Mode::Map,"click pause map");
  tap(VK_ESCAPE);render(0,true);check(mode==Mode::Pause&&highlightMask()==0,"map returns to neutral pause");
  press(menu.buttonAt(2));check(mode==Mode::Settings,"click settings");tap(VK_ESCAPE);
  auto guide=menu.buttonAt(3);move(guide.cx(),guide.cy());check(hover==3,"guide hover from real pointer message");
  tap(VK_RETURN);check(mode==Mode::Guide,"activate hovered guide");tap(VK_ESCAPE);
  press(menu.buttonAt(0));check(mode==Mode::Walk,"click resume game");tap(VK_ESCAPE);
  tap('M');tap(VK_ESCAPE);check(mode==Mode::Pause,"pause map returns to pause");
  tap('I');tap(VK_ESCAPE);check(mode==Mode::Pause,"pause guide returns to pause");
  tap('O');tap(VK_ESCAPE);tap(VK_HOME);tap(VK_RETURN);check(mode==Mode::Walk,"resume from pause");
  tap('M');tap(VK_HOME);tap(VK_RIGHT);tap(VK_DOWN);tap(VK_RETURN);
  check(mode==Mode::Walk&&player.last==11,"keyboard teleport to second floor");
  tap('M');render(.01f,true);press(MapLayout{}.rowAt(12));
  check(player.last==12&&mode==Mode::Walk,"pointer teleport to third floor");
  tap('M');if(index==300)frame(312);
  tap(VK_ESCAPE);check(mode==Mode::Walk,"walking map returns to walking");
  tap('1');noticeLeft=0;
  index+=20;
 }
 active=ready=false;
}

// Reproducible, silent 18 s preview through the same key handler, renderer and controls.
void uiPreview(){
 ready=active=true;muted=false;
 changeMode(Mode::Entry);hud::cover=0;firstPerson=true;
 HANDLE stream=GetStdHandle(STD_OUTPUT_HANDLE);
 vector<u8> pixels(4*width*height);
 auto key=[](int k,bool press){SendMessageW(window,press?WM_KEYDOWN:WM_KEYUP,k,0);};
 auto tap=[&](int k){key(k,true);key(k,false);};
 constexpr float dt=1.f/60;
 for(int i=0;i<1080;i++){
  switch(i){
   case 212:SendMessageW(window,WM_LBUTTONDOWN,MK_LBUTTON,MAKELPARAM(width/2,height/2));break;
   case 255:tap(VK_RETURN);key('W',true);break;
   case 288:testSetting(hud::CameraRow);key('W',true);break;
   case 390:key('W',false);break;
   case 417:tap(VK_ESCAPE);break;
   case 605:tap('O');break;
   case 699:testClick(hud::SettingsLayout{}.number());break;
   case 704:case 711:case 718:SendMessageW(window,WM_CHAR,i==704?'1':i==711?'.':'2',0);break;
   case 723:tap(VK_RETURN);break;
   case 732:tap(VK_ESCAPE);break;
   case 759:tap('I');break;
   case 852:tap(VK_ESCAPE);tap('M');break;
   case 903:tap(VK_RIGHT);break;
   case 930:case 952:case 976:case 996:tap(VK_DOWN);break;
   case 1020:tap(VK_RETURN);break;
  }
  if(i>=626&&i<=662){
   auto rail=hud::SettingsLayout{}.rail();
   float f=.39f-.20f*ease((i-626)/36.f);
   auto pt=MAKELPARAM(lroundf((rail.x+rail.w*f)*hud::scale),lroundf(rail.cy()*hud::scale));
   SendMessageW(window,i==626?WM_LBUTTONDOWN:i==662?WM_LBUTTONUP:WM_MOUSEMOVE,i==662?0:MK_LBUTTON,pt);
  }
  if(i>=439&&i<595){
   // Cross each option and the adjacent blank gap without moving the desktop pointer.
   int elapsed=i-439;
   auto b=hud::MenuLayout{}.buttonAt(elapsed/23);
   float y=elapsed%23<15?b.cy():b.bottom()+(hud::ui::partyStep-hud::ui::row)*.5f;
   SendMessageW(window,WM_MOUSEMOVE,0,MAKELPARAM(int(b.cx()*hud::scale),int(y*hud::scale)));
  }
  if(mode==Mode::Walk){
   for(int j=0;j<2;j++)walkTick(dt*.5f);
   helpLeft=max(0.f,helpLeft-dt);noticeLeft=max(0.f,noticeLeft-dt);
  }else{
   menuTick(dt);
  }
  render(mode==Mode::Walk?dt:0,snapNext);snapNext=false;
  sendFrame(pixels,stream);
 }
 check(mode==Mode::Walk&&player.last==14&&glGetError()==GL_NO_ERROR,"UI preview destination and GL state");
 ready=active=false;
}
