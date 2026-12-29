#pragma once
#include <imm.h>
#include "steps.h"
#include "ime.h"
bool active=false,locked=false,ready=false,useRaw=false,snapNext=true,minimized=false;
bool down[256]={},pendingJump=false;
WINDOWPLACEMENT placement{sizeof(WINDOWPLACEMENT)};
POINT beforeLock{};
void lockPointer(bool capture){
 if(testing||!window)return;
 capture=capture&&active&&mode==Mode::Walk&&!minimized&&!compose::typing;
 if(!capture){
  if(locked){
   locked=false;ClipCursor(nullptr);SetCursor(LoadCursorW(nullptr,IDC_ARROW));
   if(active&&GetForegroundWindow()==window)SetCursorPos(beforeLock.x,beforeLock.y);
  }
  return;
 }
 if(GetForegroundWindow()!=window)return;
 RECT rc{};GetClientRect(window,&rc);if(rc.right<10||rc.bottom<10)return;
 MapWindowPoints(window,nullptr,reinterpret_cast<POINT*>(&rc),2);
 if(!locked){GetCursorPos(&beforeLock);locked=true;}
 SetCursor(nullptr);
 ClipCursor(&rc);
 SetCursorPos((rc.left+rc.right)/2,(rc.top+rc.bottom)/2);
}
void endSliderDrag(){
 if(!hud::dragging())return;
 hud::draggingSensitivity=hud::draggingTime=false;
 if(GetCapture()==window)ReleaseCapture();
}
// Keep the point grabbed on the knob under the cursor, even in small windows.
void updateSlider(bool begin=false){
 using namespace hud;
 static float offset=0;
 auto rail=draggingTime?TimeLayout{}.rail():SettingsLayout{}.rail();
 if(begin){
  float gap=mouseX-(rail.x+rail.w*(draggingTime?campusTime.fraction():sensitivity.fraction()));
  offset=fabsf(gap)<=thumbR?gap:0.f;
 }
 float value=mouseX<=rail.x?0.f:mouseX>=rail.end()?1.f:(mouseX-rail.x-offset)/rail.w;
 if(draggingTime)campusTime.slide(value);else sensitivity.slide(value);
}
void changeMode(Mode to){
 endSliderDrag();
 if(sensitivity.editing)sensitivity.finish(false);
 if(auto field=editField())field->preedit.clear();
 if(compose::typing){compose::typing=false;compose::chat.clear();compose::scroll=0;}
 mode=to;syncEditor();pendingJump=false;hud::keyboard=true;hud::focus=(to==Mode::Settings||to==Mode::Time)?-1:0;
 if(to==Mode::Pause)hud::clearPauseSelection();
 if(to==Mode::Walk||to==Mode::Entry||to==Mode::Pause)hud::parent=to;
 hud::viewport(width,height);
 memset(down,0,sizeof(down));hud::hover=-1;
 lockPointer(mode==Mode::Walk);
}
void fullscreen(){
 // Preserve hidden test windows while exercising the same Win32 mode change.
 auto visible=GetWindowLongPtrW(window,GWL_STYLE)&WS_VISIBLE;
 bool wasLocked=locked;lockPointer(false);
 if(!full){
  GetWindowPlacement(window,&placement);
  if(!visible)placement.showCmd=SW_HIDE;
  MONITORINFO mi={sizeof(mi)};GetMonitorInfoW(MonitorFromWindow(window,MONITOR_DEFAULTTONEAREST),&mi);
  RECT r=mi.rcMonitor;full=true;
  SetWindowLongPtrW(window,GWL_STYLE,WS_POPUP|visible);
  SetWindowPos(window,HWND_TOP,r.left,r.top,r.right-r.left,r.bottom-r.top,SWP_FRAMECHANGED|SWP_NOACTIVATE);
 }else{
  full=false;SetWindowLongPtrW(window,GWL_STYLE,WS_OVERLAPPEDWINDOW|visible);
  SetWindowPlacement(window,&placement);
  SetWindowPos(window,nullptr,0,0,0,0,SWP_NOMOVE|SWP_NOSIZE|SWP_NOZORDER|SWP_FRAMECHANGED);
 }
 if(wasLocked)lockPointer(true);
}
struct Photograph {
 bool active=false,wasFirst=true;
 float yaw=0,pitch=0,range=0;
 void close(){
  if(!active)return;
  active=false;firstPerson=wasFirst;
  player.yaw=yaw;player.pitch=pitch;player.dist=player.wantDist=range;
  player.poseTime=0;player.salute=0;noticeLeft=0;snapNext=true;
 }
 void open(){
  if(active||!player.grounded||player.vel.xy().len()>.095f)return;
  active=true;wasFirst=firstPerson;yaw=player.yaw;pitch=player.pitch;range=player.wantDist;
  firstPerson=false;player.yaw=std::remainder(player.facing+Pi,Tau);
  player.pitch=.117f;player.dist=player.wantDist=2.88f;
  if(localSkin)player.dist=player.wantDist=max(1.84f,bodyHeight[localSkin]*1.88f);
  snapNext=true;toast(localSkin?L"角色正面   ·   C  返回":L"奶蛙正面   ·   B  摆姿势   C  返回");
 }
} photo;
bool cameraPreference(){return photo.active?photo.wasFirst:firstPerson;}
void teleport(int n){
 photo.close();
 player.warp(n);snapNext=true;
 changeMode(Mode::Walk);toast(spots[n].title);
}
void look(int dx,int dy){
 if(mode!=Mode::Walk||compose::typing)return;
 player.yaw=std::remainder(player.yaw+std::clamp(dx,-4096,4096)*sensitivity.turn,Tau);
 player.pitch=std::clamp(player.pitch+std::clamp(dy,-4096,4096)*sensitivity.turn,-1.48f,1.48f);
}
void click(int action);
void openPage(Mode to){
 if(mode==Mode::Walk||mode==Mode::Pause||mode==Mode::Entry)hud::parent=mode;
 changeMode(to);
 if(to==Mode::Map)hud::focus=hud::parent==Mode::Entry?hud::coverSpots[hud::cover]:player.last;
}
void backPage(){changeMode(hud::parent);}
void startWalk(){
 int i=hud::coverSpots[hud::cover];
 player.warp(i);snapNext=true;noticeLeft=0;helpLeft=hud::ui::brief;
 changeMode(Mode::Walk);
}
#include "online_input.h"
// Only pointer actions on the settings page can change preferences.
void adjustSetting(int action){
 using namespace hud;
 if(mode!=Mode::Settings)return;
 switch(action){
 case QualityRow:scene.setQuality(Quality((int(quality)+2)%3));break;
 case WindowRow:fullscreen();break;
 case SyncRow:
  if(swapInterval&&swapInterval(syncOn?0:1))syncOn=!syncOn;
  else toast(L"垂直同步由驱动控制");
  break;
 case PerformanceRow:
  showPerf=!showPerf;frameSample(0.f);averageMs=tailMs=0;break;
 case TimeRow:changeMode(Mode::Time);break;
 case CameraRow:photo.close();firstPerson=!firstPerson;snapNext=true;break;
 case InterfaceRow:hideHud=!hideHud;break;
 case SoundRow:muted=!muted;break;
 case minusSens:sensitivity.set(sensitivity.milli()-1);break;
 case addSens:sensitivity.set(sensitivity.milli()+1);break;
 case resetSens:sensitivity.turn=MouseSensitivity::original;break;
 case numberSens:
  if(sensitivity.editing)placeCaret(sensitivity.draft,SettingsLayout{}.input(),item);
  else sensitivity.begin();
  break;
 case slideSens:
  draggingSensitivity=true;
  if(!testing)SetCapture(window);
  updateSlider(true);break;
 case settingCount:backPage();break;
 }
}
void adjustTime(int action){
 using namespace hud;
 if(mode!=Mode::Time)return;
 switch(action){
 case timeBack:changeMode(Mode::Settings);break;
 case timeToggle:campusTime.toggle();break;
 case timeRate:campusTime.rate=(campusTime.rate+1)%3;break;
 case timeDown:campusTime.set(campusTime.value()-1);break;
 case timeUp:campusTime.set(campusTime.value()+1);break;
 case timeRail:
  draggingTime=true;
  if(!testing)SetCapture(window);
  updateSlider(true);break;
 default:
  if(action>=timePreset&&action<timePreset+4)campusTime.set(CampusClock::presets[action-timePreset]);
 }
}
void editSensitivity(int k,bool repeat){
 if(k==VK_ESCAPE||k==VK_RETURN){
  if(!repeat)sensitivity.finish(k==VK_RETURN);
 }else if(k=='V'&&down[VK_CONTROL])sensitivity.insert(compose::trim(compose::paste(window)));
 else sensitivity.draft.key(window,k,down[VK_CONTROL],down[VK_SHIFT]);
}
bool navigate(int k){
 using namespace hud;
 if(mode==Mode::Walk)return false;
 if(setupKey(k))return true;
 if(mode==Mode::Time){
  if(k==VK_ESCAPE)changeMode(Mode::Settings);
  if(k=='O')backPage();
  return true;
 }
 if(mode==Mode::Entry){
  if(k==VK_RETURN||k==VK_SPACE||k==VK_ESCAPE){lobby(Mode::Choice);return true;}
  if(k==VK_LEFT||k==VK_RIGHT){
   cover=(cover+covers+(k==VK_LEFT?-1:1))%covers;
   return true;
  }
  return false;
 }
 if(k==VK_ESCAPE){
  if(mode==Mode::Pause)changeMode(Mode::Walk);
  else backPage();
  return true;
 }
 // O and Esc can leave settings. No key activates the hovered control.
 if(mode==Mode::Settings)return k!='O';
 bool confirm=k==VK_RETURN||k==VK_SPACE;
 if(!confirm&&k!=VK_UP&&k!=VK_DOWN&&k!=VK_LEFT&&k!=VK_RIGHT&&k!=VK_TAB&&k!=VK_HOME&&k!=VK_END)return false;
 if(!keyboard&&mode==Mode::Pause)hover=MenuLayout{}.hoveredRow();
 else if(!keyboard&&hover<0)hud::draw(width,height);
 int count=mode==Mode::Map?nSpots+1:mode==Mode::Guide?1:
           pauseItems();
 if(!keyboard){
  if(hover>=0&&hover<count)focus=hover;
  else if(mode==Mode::Pause)focus=-1;
 }
 // A pointer passing over Quit must not accidentally close the game on the first Enter.
 bool armQuit=confirm&&!keyboard&&mode==Mode::Pause&&focus==count-1;
 keyboard=true;hover=-1;
 if(confirm){if(!armQuit)click(focus);return true;}
 int dir=(k==VK_UP||k==VK_LEFT||(k==VK_TAB&&down[VK_SHIFT]))?-1:1;
 if(focus<0&&k!=VK_HOME&&k!=VK_END)focus=dir>0?0:count-1;
 else if(k==VK_HOME)focus=0;
 else if(k==VK_END)focus=count-1;
 else if(k==VK_LEFT||k==VK_RIGHT){
  if(mode==Mode::Map&&focus<nSpots){
   focus=focus>=10?focus-10:min(nSpots-1,focus+10);
  }else focus=(focus+dir+count)%count;
 }else if(hud::tall&&mode==Mode::Pause&&k!=VK_TAB){
  // Traverse the two vertical columns, retaining Tab for reading order.
  int first=(count+1)/2,idx=focus/2+(focus%2)*first;
  idx=(idx+dir+count)%count;
  focus=idx<first?idx*2:(idx-first)*2+1;
 }else focus=(focus+dir+count)%count;
 return true;
}
void handleKey(int k){
 if(navigate(k))return;
 if(online::room.live()){
  if(mode==Mode::Walk&&(k=='T'||k==VK_RETURN)){beginChat();return;}
  if(mode==Mode::Pause&&k=='Y'){inviteFriend();return;}
 }
 if(k==VK_ESCAPE){changeMode(Mode::Pause);return;}
 if(k=='M'||k=='O'||k=='I'){
  Mode dest=k=='M'?Mode::Map:k=='O'?Mode::Settings:Mode::Guide;
  if(mode==dest)backPage();else openPage(dest);
  return;
 }
 if(k>=VK_F1&&k<=VK_F7){teleport(10+k-VK_F1);return;}
 if(k=='0'||k==VK_NUMPAD0){teleport(9);return;}
 if(k>='1'&&k<='9'){teleport(k-'1');return;}
 if(k>=VK_NUMPAD1&&k<=VK_NUMPAD9){teleport(k-VK_NUMPAD1);return;}
 if(k=='R'){teleport(player.last);return;}
 if(k=='C'&&mode==Mode::Walk){
  if(photo.active)photo.close();else photo.open();
  return;
 }
 if(k=='B'&&!localSkin&&mode==Mode::Walk&&player.grounded&&player.vel.xy().len()<.095f){
  if(firstPerson)photo.open();
  player.poseTime=player.poseTime>0?0:2.64f;return;
 }
 if((mode==Mode::Pause||mode==Mode::Entry)&&k=='Q'){done=true;return;}
 if(mode==Mode::Walk&&k==VK_SPACE)pendingJump=true;
}
void click(int action){
 using namespace hud;
 if(sensitivity.editing&&action!=numberSens){
  // A click elsewhere applies a valid edit. Invalid drafts never change the turn rate.
  if(!sensitivity.finish(action!=resetSens))sensitivity.finish(false);
 }
 if(action<0)return;
 if(isSetup(mode))setupAction(action);
 else if(mode==Mode::Pause){
  constexpr int keys[]={VK_ESCAPE,'M','O','I','R'};
  if(action<5)handleKey(keys[action]);
  else if(action==pauseItems()-1)handleKey('Q');
  else if(action==pauseItems()-2)returnTitle();
  else if(action==5)inviteFriend();
 }else if(mode==Mode::Map){
  if(action<nSpots)teleport(action);
  else if(action==nSpots)backPage();
 }else if(mode==Mode::Settings)adjustSetting(action);
 else if(mode==Mode::Time)adjustTime(action);
 else if(mode==Mode::Guide)backPage();
}
void cursorUI(int x,int y){
 hud::viewport(width,height);hud::pointer(x,y);
}
LRESULT CALLBACK handle(HWND w,UINT msg,WPARAM wp,LPARAM lp){
 switch(msg){
 case WM_CLOSE:endSliderDrag();done=true;lockPointer(false);return 0;
 case WM_ERASEBKGND:return 1;
 case WM_GETMINMAXINFO:
  ((MINMAXINFO*)lp)->ptMinTrackSize={hud::ui::minOuterW,hud::ui::minOuterH};return 0;
 case WM_ACTIVATEAPP:
  active=wp!=0;
  if(ready&&!active){
   endSliderDrag();
   memset(down,0,sizeof down);pendingJump=false;
   hud::mouseX=hud::mouseY=-1;hud::hover=-1;hud::keyboard=true;
   if(mode==Mode::Walk)changeMode(Mode::Pause);
   if(mode==Mode::Pause)hud::clearPauseSelection();
   lockPointer(false);
  }
  return 0;
 case WM_KILLFOCUS:
  endSliderDrag();
  if(ready&&!testing&&mode==Mode::Walk)changeMode(Mode::Pause);
  lockPointer(false);return 0;
 case WM_SIZE:
  endSliderDrag();
  minimized=wp==SIZE_MINIMIZED;
  if(!testing&&!minimized&&LOWORD(lp)>0&&HIWORD(lp)>0){width=LOWORD(lp);height=HIWORD(lp);}
  if(ready&&!minimized){hud::viewport(width,height);hud::hover=-1;hud::keyboard=true;if(mode==Mode::Pause)hud::clearPauseSelection();}
  if(locked)lockPointer(true);
  return 0;
 case WM_MOVE:if(locked)lockPointer(true);break;
 case WM_SETCURSOR:
  if(locked&&LOWORD(lp)==HTCLIENT){SetCursor(nullptr);return TRUE;}
  if(ready&&LOWORD(lp)==HTCLIENT&&mode==Mode::Settings&&hud::hover==hud::numberSens){
   SetCursor(LoadCursorW(nullptr,IDC_IBEAM));return TRUE;
  }
  if(ready&&LOWORD(lp)==HTCLIENT&&hud::hover>=0){SetCursor(LoadCursorW(nullptr,IDC_HAND));return TRUE;}
  break;
 case WM_INPUT:
  if(ready&&active&&locked&&useRaw){
   RAWINPUT raw={};UINT n=sizeof(raw);
   if(GetRawInputData((HRAWINPUT)lp,RID_INPUT,&raw,&n,sizeof(RAWINPUTHEADER))==n&&raw.header.dwType==RIM_TYPEMOUSE){
    if(raw.data.mouse.usFlags&MOUSE_MOVE_ABSOLUTE)useRaw=false;
    else look(raw.data.mouse.lLastX,raw.data.mouse.lLastY);
   }
  }
  return DefWindowProcW(w,msg,wp,lp);
 case WM_IME_SETCONTEXT:
  if(editField())return DefWindowProcW(w,msg,wp,lp&~ISC_SHOWUICOMPOSITIONWINDOW);
  break;
 case WM_IME_COMPOSITION:if(ready&&editField()){composeIME(w,lp);return 0;}break;
 case WM_IME_ENDCOMPOSITION:if(auto field=editField())field->preedit.clear();break;
 case WM_CHAR:case WM_IME_CHAR:
  if(ready&&wp>=32&&wp<=0xffff){
   if(sensitivity.editing)sensitivity.insert(wstring(1,wchar_t(wp)));
   else if(auto field=editField())field->character(wchar_t(wp));
  }
  return 0;
 case WM_KEYDOWN:
  if(ready&&wp<256){
   bool repeat=(lp&(1L<<30))!=0;
   down[wp]=true;
   if(sensitivity.editing)editSensitivity((int)wp,repeat);
   else if(editField())editKey((int)wp,repeat);
   else if(!repeat)handleKey((int)wp);
  }
  return 0;
 case WM_KEYUP:if(wp<256)down[wp]=false;return 0;
 case WM_CANCELMODE:endSliderDrag();break;
 case WM_CAPTURECHANGED:hud::draggingSensitivity=hud::draggingTime=false;break;
 case WM_LBUTTONUP:
  if(hud::dragging()){
   cursorUI(GET_X_LPARAM(lp),GET_Y_LPARAM(lp));updateSlider();endSliderDrag();
  }
  return 0;
 case WM_MOUSELEAVE:
  if(hud::dragging())return 0;
  if(mode==Mode::Pause)hud::clearPauseSelection();
  else if(!hud::keyboard){hud::mouseX=hud::mouseY=-1;hud::hover=-1;}
  return 0;
 case WM_MOUSEMOVE:
  if(ready&&active&&mode!=Mode::Walk){
   TRACKMOUSEEVENT tracking{sizeof(tracking),TME_LEAVE,w,0};TrackMouseEvent(&tracking);
   int x=GET_X_LPARAM(lp),y=GET_Y_LPARAM(lp);
   if(hud::dragging()){
    if(!(wp&MK_LBUTTON)){endSliderDrag();return 0;}
    cursorUI(x,y);updateSlider();return 0;
   }
   if(fabsf(hud::mouseX*hud::scale-x)>.5f||fabsf(hud::mouseY*hud::scale-y)>.5f){cursorUI(x,y);hud::hover=-1;}
  }
  break;
 case WM_LBUTTONDOWN:
  if(ready&&active){
   if(mode==Mode::Entry)lobby(Mode::Choice);
   else if(mode!=Mode::Walk){
    cursorUI(GET_X_LPARAM(lp),GET_Y_LPARAM(lp));hud::draw(width,height);click(hud::hover);
   }else if(compose::typing){
    cursorUI(GET_X_LPARAM(lp),GET_Y_LPARAM(lp));
    auto box=hud::chatField();
    if(box.contains(hud::mouseX,hud::mouseY)){
     box.x+=hud::sectionGap;box.w-=hud::sectionGap+hud::chatPad;
     placeCaret(compose::chat,box,hud::chatSize);
    }else endChat(false);
   }else if(!locked)lockPointer(true);
  }
  return 0;
 case WM_MOUSEWHEEL:
  if(ready&&active&&mode==Mode::Walk){
   float units=GET_WHEEL_DELTA_WPARAM(wp)/float(WHEEL_DELTA);
   if(compose::typing){scrollChat(units>0?2:-2);return 0;}
   if(firstPerson)fieldOfView=std::clamp(fieldOfView-3*units,48.f,93.f);
   else player.wantDist=std::clamp(player.wantDist-.37f*units,2.4f,7.3f);
  }
  return 0;
 case WM_ENTERSIZEMOVE:
  endSliderDrag();
  if(ready&&mode==Mode::Walk)changeMode(Mode::Pause);
  return 0;
 }
 return DefWindowProcW(w,msg,wp,lp);
}
Input keys(){
 if(compose::typing)return {};
 return {down['W']||down[VK_UP],down['A']||down[VK_LEFT],down['S']||down[VK_DOWN],down['D']||down[VK_RIGHT],
         down[VK_SHIFT]||down[VK_LSHIFT]||down[VK_RSHIFT],pendingJump};
}
// Only the dedicated preview advances while a menu is visible. Scrubbing
// owns the clock until release. App deactivation skips both tick paths.
void menuTick(float dt){
 hud::clockUI+=dt;
 if(mode==Mode::Time&&!hud::draggingTime)campusTime.advance(dt);
}
void walkTick(float dt){
 campusTime.advance(dt);
 Input input=keys();
 if(photo.active&&(input.w||input.s||input.a||input.d||input.jump))photo.close();
 player.update(input,dt);
 pendingJump=false;
 if(player.footstep){
  if(!muted)steps.play(player.surface);
  player.footstep=false;
 }
}
void render(float dt,bool snap);
// Interpolate only the view. Use the current mouse angles immediately and keep
// collision, ground state, input buffering and sounds on fixed 120 Hz ticks.
Player betweenTicks(const Player& a,const Player& b,float f){
 Player q=b;
 q.p=mix(a.p,b.p,f);q.renderZ=mix(a.renderZ,b.renderZ,f);
 q.phase=a.phase+delta(a.phase,b.phase)*f;
 q.facing=a.facing+delta(a.facing,b.facing)*f;
 q.salute=mix(a.salute,b.salute,f);q.landBend=mix(a.landBend,b.landBend,f);
 q.clock=mix(a.clock,b.clock,f);q.zoomRun=mix(a.zoomRun,b.zoomRun,f);
 q.gait=mix(a.gait,b.gait,f);q.running=mix(a.running,b.running,f);
 q.lean=mix(a.lean,b.lean,f);q.air=mix(a.air,b.air,f);
 q.dist=mix(a.dist,b.dist,f);
 return q;
}
void play(){
 initialIME=ImmAssociateContext(window,nullptr);
 RAWINPUTDEVICE dev={1,2,0,window};
 useRaw=RegisterRawInputDevices(&dev,1,sizeof(dev))==TRUE;
 steps.init();
 // Finish the first render and shader specialization before showing the window.
 firstPerson=false;render(0,true);
 firstPerson=true;render(0,true);
 changeMode(Mode::Entry);render(0,true);SwapBuffers(dc);glFinish();
 ShowWindow(window,SW_SHOWNORMAL);UpdateWindow(window);
 ready=true;active=GetForegroundWindow()==window;
 double t=now(),timeLeft=0;
 Player previous=player;
 bool pausedFrame=false;
 timeBeginPeriod(1);
 while(!done){
  MSG msg;
  while(PeekMessageW(&msg,nullptr,0,0,PM_REMOVE)){
   if(msg.message==WM_QUIT){done=true;break;}
   if(msg.message!=WM_KEYDOWN||editField()||sensitivity.editing)TranslateMessage(&msg);
   DispatchMessageW(&msg);
  }
  if(done)break;
  pollOnline();
  if(minimized||!active){
   if(!minimized&&!pausedFrame&&width>0&&height>0){
    pausedFrame=true;
    render(0,true);SwapBuffers(dc);
   }
   MsgWaitForMultipleObjects(0,nullptr,FALSE,online::room.state==online::State::Offline?120:35,QS_ALLINPUT);
   t=now();continue;
  }
  pausedFrame=false;
  double start=now();
  frameSample(float(start-t));
  float dt=(float)std::clamp(start-t,0.,.09);t=start;
  if(mode==Mode::Walk){
   if(!locked&&!compose::typing)lockPointer(true);
   if(!useRaw&&locked){
    POINT p,c{width/2,height/2};ClientToScreen(window,&c);
    GetCursorPos(&p);look(p.x-c.x,p.y-c.y);SetCursorPos(c.x,c.y);
   }
   helpLeft=max(0.f,helpLeft-dt);noticeLeft=max(0.f,noticeLeft-dt);
   if(snapNext)previous=player;
   timeLeft+=dt;
   while(timeLeft>=1./120){previous=player;walkTick(1.f/120);timeLeft-=1./120;}
  }else{
   menuTick(dt);
   timeLeft=0;previous=player;
  }
  // Blend the last two fixed ticks for smooth motion on high-refresh displays.
  // The mouse view is always current so aiming never waits for a movement tick.
  if(mode==Mode::Walk&&!snapNext){
   Player current=player;
   float f=sat(float(timeLeft*120));
   player=betweenTicks(previous,current,f);
   render(dt,false);
   current.boom=player.boom;player=current;
  }else render(mode==Mode::Walk?dt:0,snapNext);
  positionEditor();snapNext=false;SwapBuffers(dc);
  // SwapInterval already paces presentation on a synced display. A second
  // 165 Hz sleep here used to miss refresh boundaries on 240 Hz panels.
  if(mode!=Mode::Walk){
   double budget=1./35-(now()-start);
   if(budget>.0014)MsgWaitForMultipleObjects(0,nullptr,FALSE,DWORD(budget*1000),QS_ALLINPUT);
  }
 }
 online::room.leave();
 if(initialIME)ImmAssociateContext(window,initialIME);
 lockPointer(false);timeEndPeriod(1);steps.close();
}
