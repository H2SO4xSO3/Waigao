#pragma once
// Included within hud. All title shots use the live scene and leave the actual player alone.
struct CoverShot{V feet;float yaw,pitch,distance,height,turn,fov;};
constexpr CoverShot shots[]={
 {{5.8f,9.7f,.09f},.006f,.031f,2.75f,.90f,.23f,62.f},
 {{-98.49f,75.37f,.12f},Pi*.5f,.032f,2.93f,.93f,.25f,57.f},
 {{134.2f,238,.07f},-.38f,.032f,3.04f,.93f,.25f,55.f}
};
static_assert(sizeof(shots)/sizeof(*shots)==covers);

float side(){return min(W*.46f,max(sideW,W*.333f));}
float sideTop(){return H-menuFoot;}
void drawCover(int w,int h){
 viewport(w,h);
 Player saved=player;bool wasFirst=firstPerson;int savedSkin=localSkin;
 bool onboarding=isSetup(mode);localSkin=onboarding&&mode!=Mode::Choice?compose::skin:0;
 const auto& s=shots[cover];
 player=Player{};firstPerson=false;player.p=s.feet;
 player.renderZ=player.groundZ=player.p.z=terrain.floorZ(player.p,s.feet.z+.25f);
 player.yaw=s.yaw;player.pitch=s.pitch;player.facing=s.yaw+Pi+s.turn;
 player.clock=clockUI;
 player.salute=onboarding?0:ease(.5f+.64f*cosf(clockUI*.85f));
 V r=right(s.yaw),f=face(s.yaw);
 V eye=player.p+up*s.height-f*s.distance;
 float lens=1.f/tanf(s.fov*Pi/360);
 if(w<h)lens*=min(1.f,1.30f*w/h);
 if(onboarding){
  float size=bodyHeight[localSkin];
  player.facing=s.yaw+Pi+.14f+.12f*sinf(clockUI*.62f);
  float fit=tall?max(.25f,sideTop()/H):1.f;
  lens=2.f*fit;
  eye=player.p+up*(size*.515f)-f*(size*1.93f);
  scene.draw(w,h,{eye,f,r,lens,1.f},tall?0.f:side()/W,tall?1.f-fit:0.f);
 }else scene.draw(w,h,{eye,f*cosf(s.pitch)-up*sinf(s.pitch),r,lens,mode==Mode::Entry?1.f:0.f});
 localSkin=savedSkin;firstPerson=wasFirst;player=saved;
}
void building(float x,float y,float size){
 // Lide Hall's glass central bay, flag, two wings and raised roof.
 glPushMatrix();glTranslatef(x,y,0);glScalef(size/340,size/340,1);
 auto p=[](std::initializer_list<V> pts){path(pts,sea,1.45f,.30f);};
 p({{0,0},{340,0}});p({{18,0},{18,-43},{64,-43},{64,-61},{130,-61},{130,-71},{210,-71},{210,-61},{276,-61},{276,-43},{322,-43},{322,0}});
 p({{102,-61},{102,-71},{97,-79},{243,-79},{238,-71},{238,-61}});
 p({{98,-71},{242,-71}});p({{130,-61},{130,0}});p({{210,-61},{210,0}});
 p({{143,0},{143,-58},{197,-58},{197,0}});p({{170,-79},{170,-109}});
 p({{170,-108},{194,-106},{191,-99},{194,-93},{170,-95}});
 for(int k=0;k<5;k++){
  float h=-9.f-11*k;p({{143,h},{197,h}});
  for(float j:{26.f,72.f,220.f,284.f})for(int i=0;i<3;i++){
   float u=j+14*i;
   if((u<64||u>276)&&k>=3)continue;
   p({{u,h},{u,h-5},{u+7,h-5},{u+7,h}});
  }
 }
 for(int k=0;k<=4;k++){float x=148.f+11*k;p({{x,0},{x,-58}});}
 glPopMatrix();
}
void stationary(){
 if(tall){
  float top=sideTop();
  rect({0,top-pad,W,pad},paper,.46f);
  rect({0,top,W,H-top},paper);
  for(float x=0;x<W;x+=grid)rect({x,top,hair,H-top},rule,.10f);
  for(float y=top;y<H;y+=grid)rect({0,y,W,hair},rule,.10f);
  return;
 }
 float a=side()+tilt*.5f,b=side()-tilt*.5f;
 auto sheet=[&](float dx,u32 c,float alpha){
  poly({{0,0},{a+dx,0},{b+dx,H},{0,H}},c,alpha);
 };
 sheet(pad,shadow,.08f);sheet(group,white,.58f);sheet(small,foam,.74f);sheet(0,paper,1);
 for(float x=grid;x<a;x+=grid)rect({x,0,hair,min(H,(a-x)*H/tilt)},rule,.118f);
 for(float y=grid;y<H;y+=grid)rect({0,y,a-tilt*y/H,hair},rule,.118f);
 line({a-group,0},{b-group,H},teal,pen,.39f);
 line({a-related,0},{b-related,H},teal,hair,.36f);
}
void startPage(){
 // Preserve the text-only opening. The next click chooses a game mode.
 constexpr auto prompt=L"CLICK TO START";
 float x=W*.5f,y=H*startY;
 if(cover==1)text(prompt,x,y+pen,startSize,deep,true,.5f,.95f,true);
 text(prompt,x,y,startSize,cover==1?white:deep,true,.5f,1,true);
}
struct MenuLayout{
 float left=tall?(W-menuW*2-gap)*.5f:(side()-menuW)*.5f-small;
 float start=tall?sideTop()+menuFoot*.46f:(H-(pauseItems()-1)*partyStep-button)*.5f+menuStep;
 Box buttonAt(int i)const{
  if(tall)return {left+(i%2)*(menuW+gap),start+(i/2)*partyStep,menuW,row};
  return {left,start+i*partyStep,menuW,row};
 }
 int hoveredRow()const{
  for(int i=0;i<pauseItems();i++)if(buttonAt(i).contains(mouseX,mouseY))return i;
  return -1;
 }
};
void pausePage(){
 MenuLayout m;
 rect({0,0,W,H},shadow,.41f);
 stationary();
 float x=m.left,base=m.start-menuStep;
 bool multiplayer=online::room.live();
 text(multiplayer?L"多人游戏":L"已暂停",tall?W*.5f:x,base-cap,multiplayer?partyTitle:display,ink,true,tall?.5f:0);
 const auto area=location();
 float pos=tall?(W-raster(area,item,true).w-emblem)*.5f:x;
 iconAt(Glyph::Pin,pos+related,base,iconLarge,sea);
 text(area,pos+inset,base,item,sea,true);
 if(!tall)plane(x+menuW-gap,base-cap,cap,-9);
 Glyph glyphs[]={Glyph::Play,Glyph::Map,Glyph::Tune,Glyph::Book,Glyph::Reset,
  multiplayer?Glyph::Copy:Glyph::Back,multiplayer?Glyph::Back:Glyph::Exit,Glyph::Exit};
 const wchar_t* names[]={L"继续游戏",L"校园地图",L"游戏设置",L"操作指南",L"返回出发点",
  multiplayer?L"复制邀请":L"返回标题",multiplayer?L"离开房间":L"退出游戏",L"退出游戏"};
 const wchar_t* hints[]={L"Esc",L"M",L"O",L"I",L"R",multiplayer?L"Y":L"",multiplayer?L"":L"Q",L"Q"};
 hover=keyboard?-1:m.hoveredRow();
 int selected=keyboard?focus:hover;
 for(int i=0;i<pauseItems();i++){
  Box b=m.buttonAt(i);
  bool over=selected==i,quit=i==pauseItems()-1;
  u32 fg=over?white:quit?mutedInk:ink;
  if(over){
   rounded({b.x,b.y+unit,b.w,b.h},rMid,shadow,.15f);
   rounded(b,rMid,quit?red:sea);
   rounded({b.x+small,b.cy()-related,unit,pad},pen,yellow);
  }
  iconAt(glyphs[i],b.x+margin,b.cy(),iconLarge,over?white:quit?mutedInk:sea);
  text(names[i],b.x+cap,b.cy(),lead,fg,true);
  if(*hints[i])key(hints[i],b.end()-air,b.cy(),i?keyWidth:shortcut+small,over);
 }
 float bottom=tall?H-inset:H-margin;
 if(!tall&&!multiplayer&&m.buttonAt(pauseItems()-1).bottom()<bottom-menuStep){
  float end=side()-tilt*.5f;
  building(end-menuW*.79f,bottom+unit,menuW*.68f);
 }
 wstring footer=L"外高   /   v0.6.0";
 if(multiplayer){
  footer=std::to_wstring(online::room.count())+L" / "+std::to_wstring(online::room.limit)+L" 人在线";
  if(online::room.ping>=0)footer+=L"    "+std::to_wstring(online::room.ping)+L" ms";
  if(!compose::status().empty())footer=compose::status();
 }
 text(footer,tall?W*.5f:x,bottom-small,label,mutedInk,true,tall?.5f:0);
}

void pageTitle(Box page,const wchar_t* name,Glyph symbol,int backID){
 float x=page.x+margin,y=page.y+air;
 iconAt(symbol,x+group,y,emblem,sea);
 text(name,x+air,y,title,ink,true);
 Box back{page.end()-inset-air*2,y-hit*.5f,air*2,hit};
 if(hot(backID,back))rounded(back,rSmall,foam);
 key(L"Esc",back.x+pad,y,hit);
 text(L"返回",back.x+shortcut,y,body,sea,true);
 ruleAt(x,page.y+air*2,page.w-2*margin);
}
struct SettingsLayout{
 Box page{(W-pageW)*.5f,(H-pageH)*.5f,pageW,pageH};
 Box setting(int i)const{
  return {page.x+inset,page.y+air*2+group+i*optionsStep+(i>=4?pad:0),page.w-2*inset,row};
 }
 Box adjust(bool plus)const{
  auto b=setting(settingCount-1);
  return {b.end()-group-hit-(plus?0:hit*3),b.cy()-hit*.5f,hit,hit};
 }
};
int sensitivityPct(){return int(sensitivity*100/.00185f+.5f);}
void settingsPage(){
 SettingsLayout m;auto b=m.page;
 paperPage(b);pageTitle(b,L"游戏设置",Glyph::Tune,settingCount);
 const wchar_t* names[]={L"画面质量",L"显示模式",L"垂直同步",L"帧率与耗时",L"漫游视角",L"漫游界面",L"脚步声",L"鼠标灵敏度"};
 const wchar_t* shortcuts[]={L"P",L"F11",online::room.live()?L"F8":L"T",L"G",L"V",L"H",L"N",L"− / +"};
 const wchar_t* values[]={profileName(),full?L"无边框全屏":L"窗口",nullptr,nullptr,firstPerson?L"第一人称":L"第三人称"};
 bool flags[]={false,false,syncOn,showPerf,false,!hideHud,!::muted};
 for(int i=0;i<settingCount;i++){
  auto r=m.setting(i);
  bool selected=hot(i,r);
  if(i==4)ruleAt(r.x+small,r.y-group,r.w-group);
  if(selected){
   rounded(r,rSmall,foam);
   rounded({r.x,r.cy()-related,unit,pad},pen,sea);
  }
  float x=r.x+pad,y=r.cy(),end=r.end()-pad;
  key(shortcuts[i],x+pad,y,shortcut);
  text(names[i],x+cap,y,item,selected?sea:ink,true);
  if(i==7){
   for(int side:{0,1}){
    Box btn=m.adjust(side==1);
    bool active=hot(side?addSens:minusSens,btn);
    circle(btn.cx(),y,icon,active?sea:white);
    loop(btn.cx(),y,icon,active?sea:keyEdge,hair);
    iconAt(side?Glyph::Plus:Glyph::Minus,btn.cx(),y,icon,active?white:sea);
   }
   text(std::to_wstring(sensitivityPct())+L"%",m.adjust(true).cx()-hit*1.5f,y,item,sea,true,.5f);
  }else if(i==2&&!swapInterval){
   text(L"驱动控制",end,y,body,mutedInk,true,1);
  }else if(i==0||i==1||i==4){
   text(values[i],end-inset,y,body,sea,true,1);
   iconAt(Glyph::Forward,end-small,y,icon,sea);
  }else{
   bool on=flags[i];
   text(on?L"开启":L"关闭",end-sectionGap,y,body,on?sea:mutedInk,true,1);
   rounded({end-air,y-compactKey*.5f,air,compactKey},compactKey*.5f,on?sea:mutedInk);
   circle(end-(on?compactKey*.5f:air-compactKey*.5f),y,icon*.5f,white);
  }
 }
 float foot=b.bottom()-air;
 ruleAt(b.x+margin,foot-air,b.w-2*margin);
 text(L"设置仅在本次运行中生效",b.x+margin,foot,label,mutedInk);
 key(L"↑ ↓",b.end()-margin-hit*5,foot,hit);
 text(L"选择",b.end()-margin-hit*4+group,foot,label,ink,true,.5f);
 key(L"← →",b.end()-margin-hit*2,foot,shortcut);
 text(L"调整",b.end()-margin,foot,label,ink,true,1);
}
void guidePage(){
 Box b{(W-helpW)*.5f,(H-helpH)*.5f,helpW,helpH};
 paperPage(b);pageTitle(b,L"操作指南",Glyph::Book,0);
 const wchar_t* action[][7]={
  {L"移动",L"转向",L"按住跑步",L"跳跃",L"视角切换",L"调整视野或距离",L"灵敏度"},
  {L"校园地图",L"快速前往",L"回到出发点",L"查看角色正面",online::room.live()?L"房间聊天":L"摆姿势",L"显示或隐藏界面",L"暂停或继续"}};
 const wchar_t* controls[][7]={
  {L"W A S D  /  方向键",L"移动鼠标",L"Shift",L"空格",L"V",L"鼠标滚轮",L"−  /  +"},
  {L"M",L"0 – 9  /  F1 – F7",L"R",L"C",online::room.live()?L"T  /  回车":L"B",L"H",L"Esc"}};
 float x=b.x+margin,y=b.y+air*3,cw=(b.w-2*margin-air)*.5f;
 for(int side=0;side<2;side++){
  float left=x+side*(cw+air);
  text(side?L"探索与互动":L"移动与视角",left,y,lead,sea,true);
  for(int i=0;i<7;i++){
   float yy=y+row+i*air;
   text(action[side][i],left,yy,body,ink);
   auto s=controls[side][i];
   float w=max(hit,raster(s,label,true).w+pad);
   rounded({left+cw-w,yy-inset*.5f,w,inset},rSmall,ice);
   text(s,left+cw-w*.5f,yy,label,sea,true,.5f);
  }
 }
 ruleAt(x,b.bottom()-air*2,b.w-2*margin);
 iconAt(Glyph::Eye,x+related,b.bottom()-air,iconLarge,sea);
 text(online::room.live()?L"回车发送，Esc 取消。按 Esc 打开菜单可复制邀请，只有奶蛙可以按 B 亮掌。":L"站稳后按 C 看正面，奶蛙可以按 B 亮掌。再次按 C 或移动就能返回。",x+margin,b.bottom()-air,body,mutedInk);
}

