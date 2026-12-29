#pragma once
// Rasterizing a new area name during a sprint used to invoke GDI and create
// a texture in the middle of a frame. Build the finite walking set once on load.
void preloadWalk(){
 glActiveTexture(GL_TEXTURE0);
 for(const auto& sp:spots){
  raster(sp.title,item,true);raster(sp.title,body,true);
 }
 for(auto t:{L"东教学楼",L"东教学楼 · 内院",L"东教学楼 · 高层连廊",L"东连廊",
             L"东连廊 · 三层",L"北区",L"学生宿舍 · 东院",L"校园步道",
             L"立德楼",L"立德楼 · 东坡",L"篮球场",L"西侧楼梯间",
             L"西南教学楼 · 内院",L"西教学楼 · 三层",L"西教学楼 · 二层",L"西教学楼 · 内院",
             L"西教学楼 · 南院",L"西教学楼 · 四层",L"西教学楼 · 穿堂",L"西连廊",
             L"西连廊 · 一层"})raster(t,item,true);
 for(wchar_t c:L"0123456789.")if(c)raster(wstring(1,c),label,true);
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
void walkOverlay(){
 mini();
 float y=edge+hudBar*.5f;
 auto area=location();
 float w=raster(area,item,true).w+cap;
 rounded({edge,edge,w,hudBar},rMid,deep,.90f);
 iconAt(Glyph::Pin,edge+pad,y,iconLarge,yellow);
 text(area,edge+hit,y,item,white,true);
 if(showPerf)meter();
 float a=ease(helpLeft/fade);
 float right=W-edge,bottom=H-edge-hintH;
 // Keep menu and map hints visible after the initial movement guide fades.
 auto hint=[&](float x,const wchar_t* k,float size,const wchar_t* title,float alpha){
  key(k,x+size*.5f,bottom+hintH*.5f,size,true,alpha);
  return size+small+text(title,x+size+small,bottom+hintH*.5f,label,white,true,0,alpha);
 };
 float permanent=keyWidth+hit+small*2+group*3+gap+raster(L"地图",label,true).w+raster(L"菜单",label,true).w;
 float bx=right-permanent;
 rounded({bx,bottom,permanent,hintH},rMid,deep,.91f);
 float px=bx+group;
 px+=hint(px,L"M",keyWidth,L"地图",1)+pad+related;
 rect({px-gap,bottom+related,hair,hintH-pad},white,.32f);
 hint(px,L"Esc",hit,L"菜单",1);
 if(a>.01f){
  const wchar_t* titles[]={L"移动",L"跑步",L"跳跃",L"视角",L"奶蛙"};
  const wchar_t* keys[]={L"WASD",L"Shift",L"空格",L"V",L"C"};
  float sizes[]={sectionGap,shortcut,air,keyWidth,keyWidth};
  float total=group*2;int n=0;
  for(;n<5;n++){
   float add=sizes[n]+small+raster(titles[n],label,true).w+(n?gap:0);
   if(total+add>bx-edge-hudMapR*2-air)break;
   total+=add;
  }
  float x=bx-total-related;
  rounded({x,bottom,total,hintH},rMid,deep,.91f*a);x+=group;
  for(int i=0;i<n;i++)x+=hint(x,keys[i],sizes[i],titles[i],a)+gap;
 }
 if(noticeLeft>0){
  float nw=raster(notice,body,true).w+cap,alpha=ease(noticeLeft/fade);
  float yy=showPerf&&W<perfW*2+nw+edge*2+group?y+hudBar+related:y;
  float left=(W-nw)*.5f;
  rounded({left,yy-hudBar*.5f,nw,hudBar},rMid,deep,.92f*alpha);
  iconAt(Glyph::Check,left+pad,yy,icon,mint,alpha);
  text(notice,left+hit,yy,body,white,true,0,alpha);
 }
 if(firstPerson){circle(W*.5f,H*.5f,dot+pen,deep,.6f);circle(W*.5f,H*.5f,dot,white,.96f);}
}

