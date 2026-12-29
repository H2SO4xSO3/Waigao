#pragma once
// Run against the packed game with --test --ui, without activating the window.
void uiCheck(){
 using namespace hud;
 ready=active=true;
 auto tap=[](int k){
  SendMessageW(window,WM_KEYDOWN,k,0);SendMessageW(window,WM_KEYUP,k,0);
 };
 auto point=[](V p){return MAKELPARAM(lroundf(p.x*hud::scale),lroundf(p.y*hud::scale));};
 auto press=[&](Box r){hud::viewport(width,height);SendMessageW(window,WM_LBUTTONDOWN,MK_LBUTTON,point({r.cx(),r.cy()}));};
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
  tap('O');check(mode==Mode::Settings,"settings shortcut");
  tap(VK_DOWN);frame(index+2);
  SettingsLayout opts;
  auto q=quality;press(opts.setting(0));check(q!=quality,"quality button");
  tap('P');tap('P');check(q==quality,"quality round trip");
  press(opts.setting(3));check(showPerf,"enable frame timings");press(opts.setting(3));
  press(opts.setting(4));check(!firstPerson,"camera preference");press(opts.setting(4));
  press(opts.setting(5));check(hideHud,"hide HUD option");press(opts.setting(5));
  press(opts.setting(6));check(muted,"mute button");press(opts.setting(6));
  float initial=sensitivity;
  press(opts.adjust(false));check(sensitivity<initial,"decrease sensitivity");
  press(opts.adjust(true));check(fabsf(sensitivity-initial)<1e-7f,"restore sensitivity");
  tap(VK_LEFT);check(focus==settingCount-1&&sensitivity<initial,"mouse to keyboard sensitivity focus");
  tap(VK_RIGHT);check(fabsf(sensitivity-initial)<1e-7f,"keyboard restores sensitivity");
  tap(VK_ESCAPE);check(mode==Mode::Entry,"settings return to start");
  tap('I');frame(index+3);check(mode==Mode::Guide,"open controls by keyboard");
  tap(VK_ESCAPE);tap(VK_RETURN);tap(VK_RETURN);
  check(mode==Mode::Walk&&player.last==0&&!hideHud&&!showPerf,"title enters plaza");
  frame(index+4);
  helpLeft=0;tap('G');for(int i=0;i<150;i++)frameSample(.0053f);
  tap('C');frame(index+5);tap('C');tap('G');
  tap(VK_ESCAPE);frame(index+6);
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
   case 288:tap('V');break;
   case 390:key('W',false);break;
   case 417:tap(VK_ESCAPE);break;
   case 605:tap('O');break;
   case 651:case 670:case 689:tap(VK_DOWN);break;
   case 732:tap(VK_ESCAPE);break;
   case 759:tap('I');break;
   case 852:tap(VK_ESCAPE);tap('M');break;
   case 903:tap(VK_RIGHT);break;
   case 930:case 952:case 976:case 996:tap(VK_DOWN);break;
   case 1020:tap(VK_RETURN);break;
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
   hud::clockUI+=dt;
  }
  render(mode==Mode::Walk?dt:0,snapNext);snapNext=false;
  sendFrame(pixels,stream);
 }
 check(mode==Mode::Walk&&player.last==14&&glGetError()==GL_NO_ERROR,"UI preview destination and GL state");
 ready=active=false;
}
