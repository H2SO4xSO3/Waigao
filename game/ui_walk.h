#pragma once
// Rasterizing a new area name during a sprint used to invoke GDI and create
// a texture in the middle of a frame. Build the finite walking set once on load.
void preloadWalk(){
 glActiveTexture(GL_TEXTURE0);
 for(const auto& sp:spots){
  raster(sp.title,item,true);raster(sp.title,body,true);
 }
 for(auto t:{L"东教学楼",L"东教学楼 · 内院",L"东教学楼 · 高层连廊",L"东连廊",
             L"立德楼 · 桥下校道",L"立德楼 · 西连廊",L"东连廊 · 一层",L"桥下步道",L"田径场 · 西侧网门",L"田径场 · 南侧网门",
             L"东连廊 · 三层",L"北区",L"学生宿舍 · 东院",L"学生宿舍 · 西院",L"校园步道",
             L"立德楼",L"立德楼 · 东坡",L"篮球场",L"西侧楼梯间",L"二餐",L"超市",L"体育馆 · 东侧校道",
             L"体育馆 · 西侧校道",L"体育馆 · 北侧校道",L"二餐与超市之间",L"北侧校道",
             L"篮球场 · 公厕",L"篮球场 · 雨棚",L"球场林荫道",L"东院 · 看台后路",
             L"田径场 · 主席台",L"田径场 · 西看台",L"体育馆 · 东门",L"体育馆 · 西门",L"立德楼 · 后门",
             L"西南教学楼",L"东教学楼 · 后楼",L"西教学楼 · 后楼",L"西南教学楼 · 后楼",
             L"西南教学楼 · 内院",L"西教学楼 · 三层",L"西教学楼 · 二层",L"西教学楼 · 内院",
             L"西教学楼 · 南院",L"西教学楼 · 四层",L"西教学楼 · 穿堂",L"西连廊",
             L"西连廊 · 一层"})raster(t,item,true);
 for(wchar_t c:L"0123456789.:")if(c)raster(wstring(1,c),label,true);
 raster(L"FPS",tiny,true);raster(L"ms",tiny,false);raster(L"P95",tiny,false);
 raster(L"校园地图",label,true);raster(L"M",tiny,true);
 for(auto t:{L"流畅",L"均衡",L"精细"}){
  raster(t,label,true);raster(wstring(L"画质　")+t,body,true);
 }
 glBindTexture(GL_TEXTURE_2D,0);
}

void mini(){
 float r=hudMapR,x=edge+r,y=H-edge-r;
 circle(x,y+unit,r+ring+pen,shadow,.28f);
 circle(x,y,r+ring+hair,deep,.97f);circle(x,y,r+pen,paper);
 glEnable(GL_TEXTURE_2D);glBindTexture(GL_TEXTURE_2D,scene.map.col);color(white);
 V a=right(player.yaw),b=face(player.yaw);
 auto point=[&](float dx,float dy){
  mapVertex(player.p+(a*dx-b*dy)*miniZoom,x+dx,y+dy);
 };
 glBegin(GL_TRIANGLE_FAN);
 point(0,0);for(int i=0;i<=100;i++){float u=Tau*i/100;point(r*cosf(u),r*sinf(u));}
 glEnd();glDisable(GL_TEXTURE_2D);
 glBegin(GL_TRIANGLE_FAN);color(white,.65f);glVertex2f(x,y);
 for(int i=-12;i<=12;i++){float t=i*.053f;color(white,.16f);glVertex2f(x+r*sinf(t),y-r*cosf(t));}glEnd();
 for(const auto& sp:spots){
  V d=(sp.spawn-player.p).xy()/miniZoom;
  if(d.len()<icon||d.len()>r-small)continue;
  float dx=::dot(d,a),dy=-::dot(d,b);
  circle(x+dx,y+dy,bar,deep);circle(x+dx,y+dy,unit,yellow);
 }
 for(int i=0;i<12;i++){
  float t=i*Tau/12-player.yaw;
  V dir{sinf(t),-cosf(t)};
  line(V{x,y}+dir*(r+hair),V{x,y}+dir*(r-(i%3?unit:small)),deep,i%3?hair:pen,.75f);
 }
 float nx=x-r*sinf(player.yaw),ny=y-r*cosf(player.yaw);
 circle(nx,ny,compassR,deep);text(L"N",nx,ny,tiny,white,true,.5f);
 if(online::room.live()){
  // Keep close friends visible outside the self marker. Mark out-of-range
  // players on the rim, pointing toward their true bearing.
  vector<V> used{{nx,ny}};
  for(const auto& p:online::room.people){
   if(!p.visible||p.id==online::room.me)continue;
   V d=(p.pose.p-player.p).xy()/miniZoom;
   float dist=d.len(),angle=dist<.05f?Tau*p.id/online::capacity:atan2f(::dot(d,a),::dot(d,b));
   bool offMap=dist>r-small;
   float offset=std::clamp(dist,group+playerSpot+small,r-playerSpot-pen);
   V point{};
   for(int j=0;j<40;j++){
    float t=angle+(j%2?-1:1)*((j+1)/2)*.145f;
    point=V{x,y}+V{sinf(t),-cosf(t)}*offset;
    bool clear=true;for(size_t k=0;k<used.size();k++)
     if((used[k]-point).len()<playerSpot+(k?playerSpot:compassR)+pen)clear=false;
    if(clear)break;
   }
   used.push_back(point);
   circle(point.x,point.y,playerSpot+playerRim,deep);
   if(offMap)arrow(point.x,point.y,angle,playerSpot,accent(p.id));
   else{
    circle(point.x,point.y,playerSpot,accent(p.id));
    arrow(point.x,point.y,p.pose.facing-player.yaw,unit,deep);
   }
  }
 }
 circle(x,y,group+pen,white);circle(x,y,group,sea);arrow(x,y,0,marker,white);
}
void meter(){
 float x=W-edge-perfW,y=edge+hudBar*.5f;
 rounded({x,edge,perfW,hudBar},rMid,deep,.91f);
 x+=group;
 auto digits=[&](float v,int precision){
  wchar_t buf[20];swprintf(buf,20,precision?L"%.1f":L"%.0f",min(v,9999.f));
  for(wchar_t* p=buf;*p;p++){text(wstring(1,*p),x,y,label,white,true);x+=*p==L'.'?bar:related-hair;}
 };
 digits(averageMs>.002f?1000.f/averageMs:0,0);text(L"FPS",x+unit,y,tiny,mint,true);
 x+=air;digits(averageMs,1);text(L"ms",x+unit,y,tiny,white);
 x+=margin;text(L"P95",x,y,tiny,white);x+=inset;
 digits(tailMs,1);text(L"ms",x+unit,y,tiny,white);
 text(profileName(),W-edge-group,y,label,mint,true,1);
}
#include "ui_chat.h"

Box locationBox(){
 float w=raster(location(),body,true).w+menuStep+timeReadoutW;
 return {edge+2*hudMapR+miniLocGap,H-edge-miniLocH,w,miniLocH};
}
void walkOverlay(){
 if(hideHud){if(compose::typing)chatLog();if(showPerf)meter();return;}
 heads();
 mini();
 auto loc=locationBox();
 rounded(loc,rMid,deep,.9f);
 iconAt(Glyph::Pin,loc.x+gap,loc.cy(),icon,yellow);
 text(location(),loc.x+keyWidth,loc.cy(),body,white,true);
 float x=loc.end()-timeReadoutW;
 rect({x-small,loc.cy()-related,hair,pad},white,.37f);
 iconAt(campusTime.paused?Glyph::Pause:Glyph::Clock,x+small,loc.cy(),iconSmall,campusTime.paused?yellow:mint);
 x+=pad;
 for(wchar_t c:campusTime.display()){
  text(wstring(1,c),x,loc.cy(),label,white,true);
  x+=c==L':'?timeColonAdvance:timeDigitAdvance;
 }
 chatLog();
 if(showPerf)meter();
 float y=edge+hudBar*.5f;
 if(noticeLeft>0){
  float nw=raster(notice,body,true).w+cap,alpha=ease(noticeLeft/fade);
  float yy=showPerf&&W<perfW*2+nw+edge*2+group?y+hudBar+related:y;
  float left=(W-nw)*.5f;
  rounded({left,yy-hudBar*.5f,nw,hudBar},rMid,deep,.92f*alpha);
  iconAt(Glyph::Check,left+pad,yy,icon,mint,alpha);
  text(notice,left+hit,yy,body,white,true,0,alpha);
 }
 if(firstPerson&&!compose::typing){circle(W*.5f,H*.5f,dot+pen,deep,.6f);circle(W*.5f,H*.5f,dot,white,.96f);}
}

