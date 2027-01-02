#pragma once
#include "scene.h"
#include "ui_tokens.h"
#include "compose.h"
enum class Mode {Walk,Pause,Map,Entry,Settings,Time,Guide,Choice,Name,Skin,Room};
bool isSetup(Mode at){
 return at==Mode::Choice||at==Mode::Name||at==Mode::Skin||at==Mode::Room;
}
Mode mode=Mode::Walk;
compose::Field* editField(){
 return mode==Mode::Name?&compose::nickname:mode==Mode::Walk&&compose::typing?&compose::chat:nullptr;
}
bool full=false,muted=false,hideHud=false;
bool cameraPreference();
bool syncOn=true,showPerf=false;
float averageMs=0,tailMs=0;
void frameSample(float elapsed){
 static float samples[512];static int n=0;static float time=0;
 if(!showPerf||elapsed<=0||mode!=Mode::Walk){time=0;n=0;return;}
 samples[n++]=elapsed*1000.f;time+=elapsed;
 if(time>=.48f||n>=512){
  averageMs=time*1000.f/n;
  std::sort(samples,samples+n);tailMs=samples[n*95/100];
  time=0;n=0;
 }
}
#include "sensitivity.h"
float helpLeft=hud::ui::brief,noticeLeft=0;
wstring notice;
void toast(const wchar_t* s){notice=s;noticeLeft=hud::ui::noticeTime;}

namespace hud {
using namespace ui;
Mode parent=Mode::Walk;
int hover=-1,focus=0,cover=0;
bool keyboard=true,tall=false;
float W=1600,H=900,scale=1,mouseX=-1,mouseY=-1,clockUI=0;
constexpr int coverSpots[]={0,14,6};
constexpr int covers=sizeof(coverSpots)/sizeof(*coverSpots);
enum Setting { QualityRow, WindowRow, SyncRow, PerformanceRow, TimeRow, CameraRow, InterfaceRow, SoundRow,
               SensitivityRow, settingCount, minusSens, addSens, resetSens, slideSens, numberSens,
               timeToggle, timeRate, timeBack, timeRail, timeDown, timeUp, timePreset };
bool draggingSensitivity=false,draggingTime=false;
bool dragging(){return draggingSensitivity||draggingTime;}
int pauseItems(){return online::room.live()?8:7;}
bool onCover(){return mode==Mode::Entry||isSetup(mode)||(mode!=Mode::Walk&&mode!=Mode::Pause&&parent==Mode::Entry);}
#include "ui_paint.h"
void viewport(int w,int h){
 bool menu=mode==Mode::Entry||mode==Mode::Pause||isSetup(mode);
 tall=(menu||mode==Mode::Map)&&h>w*portraitRatio;
 float mw=mode==Mode::Map?mapMinW:minW,mh=mode==Mode::Map?mapMinH:minH;
 if(tall){mw=tallW;mh=mode==Mode::Map?tallH:tallMenuH;}
 float ideal=tall?w/(tallW+inset):min(h/idealH,w/idealW);
 // Keep the UI legible in small native windows and cap its height on ultrawide screens.
 scale=min(min(w/mw,h/mh),max(1.f,ideal));
 W=w/scale;H=h/scale;
}
bool hot(int id,Box b){
 if(!keyboard&&b.contains(mouseX,mouseY)){hover=id;return true;}
 return keyboard&&focus==id;
}
void pointer(int x,int y){
 mouseX=x/scale;mouseY=y/scale;keyboard=false;
 if(mode==Mode::Pause)focus=-1;
}
void clearPauseSelection(){
 mouseX=mouseY=-1;hover=focus=-1;keyboard=false;
}
void paperPage(Box b){
 rect({0,0,W,H},shadow,.62f);
 rounded({b.x,b.y+small,b.w,b.h},rLarge,shadow,.28f);
 rounded(b,rLarge,paper);
}
void ruleAt(float x,float y,float length){
 rect({x,y,length,hair},border);
}
const wchar_t* location(){
 auto p=player.p;
 // At a destination, prefer the precise named level over the surrounding block.
 if((p-spots[player.last].spawn).xy().len()<2.f&&fabsf(p.z-spots[player.last].spawn.z)<1.55f)return spots[player.last].title;
 if(p.y<-34|| (p.y<2&&fabsf(p.x)<60)||(p.y<11&&fabsf(p.x)<46&&fabsf(p.x)>17))return L"商贸路 · 校门";
 if(fabsf(p.x-144.63f)<2.35f&&fabsf(p.y-183.78f)<1.74f)return L"田径场 · 南侧网门";
 if(p.z<3.5f){
  if(fabsf(p.y-248.15f)<4.24f&&fabsf(p.x+8.f)<41.65f)return L"学生宿舍 · 东院";
  if(fabsf(p.y-225.85f)<4.24f&&fabsf(p.x+88.f)<37.50f)return L"学生宿舍 · 西院";
 }
 if(p.x>40.72f&&p.x<56.3f&&(fabsf(p.y-204.91f)<2.1f||fabsf(p.y-232.16f)<2.1f||fabsf(p.y-288.64f)<2.1f))
  return L"田径场 · 西侧网门";
 if(p.x>44.75f&&p.x<55.8f&&p.y>234.9f&&p.y<285.9f)
  return fabsf(p.y-260.4f)<7.95f?L"田径场 · 主席台":L"田径场 · 西看台";
 if(p.x>26&&p.x<=44.75f&&p.y>=209&&p.y<286)return L"东院 · 看台后路";
 if(p.x>-46&&p.x<33.78f&&p.y>=199&&p.y<209)return L"体育馆 · 北侧校道";
 if(fabsf(p.y-167)<9&&p.x>23&&p.x<40.72f)return L"体育馆 · 东门";
 if(p.x>=33.78f&&p.x<=40.72f&&p.y>=118&&p.y<209)return L"体育馆 · 东侧校道";
 if(fabsf(p.y-167)<9&&p.x< -33&&p.x> -45)return L"体育馆 · 西门";
 if(p.x>142.4f&&p.y>=119&&p.y<184)return p.y<158?L"篮球场 · 雨棚":L"篮球场 · 公厕";
 if(p.x>69&&p.y>106.9f&&p.y<112.9f)return L"球场林荫道";
 if(p.x< -119.5f&&p.x> -138&&p.y>61&&p.y<87.7f)return L"西教学楼 · 后楼";
 if(p.x>118.6f&&p.x<137&&p.y>22&&p.y<49.8f)return L"东教学楼 · 后楼";
 if(p.x< -104&&p.x> -127&&p.y> -13&&p.y<13.7f)return L"西南教学楼 · 后楼";
 if(p.y>99.8f&&p.y<117.9f&&fabsf(p.x)<7.5f)return L"立德楼 · 后门";
 if(p.x< -81.9f&&p.x> -120.5f&&p.y>61&&p.y<87.7f)return p.z>10?L"西教学楼 · 四层":L"西教学楼 · 内院";
 if(p.x< -69.f&&p.x> -74.2f&&p.y>70.f&&p.y<78.9f&&p.z>7)return L"西教学楼 · 三层";
 if(p.x>81&&p.x<119.5f&&p.y>22&&p.y<49.8f)return L"东教学楼 · 内院";
 if(p.x< -78&&p.x> -103&&p.y> -13&&p.y<14)return L"西南教学楼 · 内院";
 if(p.x< -78&&p.x> -114&&p.y>28&&p.y<47)return L"西教学楼 · 南院";
 if(p.x < -73.4f&&p.x > -78.52f&&p.y>=118.5f&&p.y<128)return L"西侧楼梯间";
 if(p.x < -73.4f&&p.x > -78.52f&&p.y>=87.7f&&p.y<118.5f){
  if(p.y<101.95f)return p.z>7?L"西教学楼 · 三层":p.z>3?L"西教学楼 · 二层":L"西教学楼 · 穿堂";
  return p.z>7?L"西连廊 · 三层":p.z>3?L"西连廊 · 二层":L"西连廊 · 一层";
 }
 if(p.x>=-55.6f&&p.x<=-33.2f&&p.y>=122.64f&&p.y<201.58f)return L"体育馆 · 西侧校道";
 if(p.x>=-55.6f&&p.x<=-45.f&&p.y>=116.34f&&p.y<122.64f)return L"体育馆 · 西侧校道";
 if(p.x>=-54.465f&&p.x<=-46.f&&p.y>=201.58f&&p.y<209)return L"体育馆 · 北侧校道";
 if(p.x> -124&&p.x< -55.6f&&p.y>=115&&p.y<150.61f)return L"二餐";
 if(p.x> -124&&p.x< -55.6f&&p.y>=150.61f&&p.y<=155.93f)return L"二餐与超市之间";
 if(p.x> -115&&p.x< -55.6f&&p.y>155.93f&&p.y<178)return L"超市";
 if(p.x < -43&&p.x > -88&&p.y>102&&p.y<127)return L"西连廊";
 if(p.y>=62&&p.y<72&&fabsf(p.x)<24&&fabsf(p.x)>7)return p.x<0?L"立德楼 · 西坡":L"立德楼 · 东坡";
 if(p.z<3.f){
  if(fabsf(p.y-93.35f)<2.24f){
   float x=fabsf(p.x);
   if(x>45.28f&&x<55.48f)return L"立德楼 · 桥下校道";
   if(p.x< -40.43f&&p.x> -64.51f)return L"立德楼 · 西连廊";
   if(p.x>40.43f&&p.x<71.46f)return L"东连廊 · 一层";
  }
  if(fabsf(p.x-68.65f)<2.24f&&p.y>64&&p.y<91.11f)
   return p.y>72.41f&&p.y<79.32f?L"桥下步道":L"东连廊 · 一层";
 }
 if(p.y>=53.5f&&p.y<104&&fabsf(p.x)<21)return L"立德楼";
 if(p.y<70&&fabsf(p.x)<46)return L"卓越广场";
 if(p.x>42&&p.x<71&&p.y>=63&&p.y<97)return p.z>7?L"东连廊 · 三层":p.z>3?L"东连廊 · 二层":L"东连廊";
 if(p.y<81&&p.x>51)return p.z>7?L"东教学楼 · 高层连廊":L"东教学楼";
 if(p.x>69&&p.y>79&&p.y<110)return L"乒乓球场";
 if(p.x>48&&p.y>=110&&p.y<184)return L"篮球场";
 if(p.x>44.75f&&p.y>=184)return L"田径场";
 if(p.y>189&&p.y<263&&p.x>-126&&p.x<-48)return L"学生宿舍 · 西院";
 if(p.y>211&&p.y<285&&p.x>=-48&&p.x<31)return L"学生宿舍 · 东院";
 if(p.x>=33.78f&&p.x<=40.72f&&p.y>=286&&p.y<347.49f)return L"北侧校道";
 if(p.y>201)return L"北区";
 if(p.y>103&&p.x>-43&&p.x<43)return L"体育馆";
 if(p.x<-54&&p.y<27.96f)return L"西南教学楼";
 if(p.x<-54&&p.y<113)return L"西教学楼";
 if(p.y<104&&fabsf(p.x)<45)return L"立德楼";
 return L"校园步道";
}

#include "ui_time.h"
#include "ui_menu.h"
#include "ui_party.h"
#include "ui_map.h"
#include "ui_walk.h"
void draw(int w,int h){
 hover=-1;
 if(mode==Mode::Walk&&hideHud&&!compose::typing&&!showPerf)return;
 viewport(w,h);
 glViewport(0,0,w,h);
 glUseProgram(0);glBindVertexArray(0);glActiveTexture(GL_TEXTURE0);glDisable(GL_TEXTURE_2D);glDisable(GL_DEPTH_TEST);
 glEnable(GL_BLEND);glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA);
 glMatrixMode(GL_PROJECTION);glLoadIdentity();glOrtho(0,W,H,0,-1,1);
 glMatrixMode(GL_MODELVIEW);glLoadIdentity();
 switch(mode){
 case Mode::Entry:startPage();break;
 case Mode::Choice:case Mode::Name:case Mode::Skin:case Mode::Room:setupPage();break;
 case Mode::Pause:pausePage();break;
 case Mode::Map:mapPanel();break;
 case Mode::Settings:settingsPage();break;
 case Mode::Time:timePage();break;
 case Mode::Guide:guidePage();break;
 case Mode::Walk:walkOverlay();break;
 }
 glDisable(GL_BLEND);glDisable(GL_TEXTURE_2D);glColor4f(1,1,1,1);
}
}

