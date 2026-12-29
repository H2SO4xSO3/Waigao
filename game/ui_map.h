#pragma once
// Map UVs match the orthographic pass in Scene::init. World Y grows northward.
void mapVertex(V q,float x,float y){
 glTexCoord2f(.5f+q.x/512,.5f+(q.y-165.f)/512);glVertex2f(x,y);
}
wstring codeFor(int i){return i>=10?L"F"+std::to_wstring(i-9):std::to_wstring((i+1)%10);}
struct MapLayout{
 float width=tall?mapTallW:mapPageW,height=tall?mapTallH:mapPageH;
 Box page{(W-width)*.5f,(H-height)*.5f,width,height};
 Box chart{tall?page.cx()-chartW/2:page.x+group,page.y+group,chartW,chartH};
 float top=tall?chart.bottom()+group:chart.y;
 float left=tall?page.cx()-(mapSide-margin)*.5f:chart.end()+inset;
 float col=(mapSide-margin-gap)*.5f;
 Box rowAt(int i)const{
  return {left+(i>=10?col+gap:0),top+air*3+(i>=10?i-10:i)*spotStep,col,spotHit};
 }
 Box back()const{return {left+2*col+gap-air*2,top+pad,air*2,hit};}
 V plot(V p)const{return {chart.cx()+p.x*chart.h/mapSpan,chart.cy()-(p.y-158)*chart.h/mapSpan};}
 V anchor(int i)const{return plot(spots[i].spawn);}
 V pin(int i)const{
  // Screen-space leaders separate the two floors and the west courtyard cluster.
  constexpr V offset[]={{42,-10},{-42,8},{-14,47},{40,-4},{37,-29},{-16,-47},{-48,-20},
   {-42,-19},{47,1},{42,21},{19,-43},{-51,-31},{-6,-52},{28,-36},{-43,40},{-42,-25},{45,10}};
  static_assert(sizeof(offset)/sizeof(*offset)==nSpots);
  return anchor(i)+offset[i];
 }
 int target(float mx,float my)const{
  if(back().contains(mx,my))return nSpots;
  for(int i=0;i<nSpots;i++)
   if(rowAt(i).contains(mx,my)||(pin(i)-V{mx,my}).len2()<sq(pinHit))return i;
  return -1;
 }
};
struct PlayerPin{
 int id;V original,point;Box label;
};
vector<PlayerPin> locatePlayers(const MapLayout& m,V self){
 vector<PlayerPin> labels;
 vector<Box> blocked;
 blocked.push_back({m.chart.x,m.chart.y,air+margin,air+margin});
 for(int j=0;j<nSpots;j++){
  V p=m.pin(j);
  blocked.push_back({p.x-pinHot,p.y-pinHot,pinHot*2,pinHot*2});
 }
 float radius=marker+bold;
 blocked.push_back({self.x-radius,self.y-radius,2*radius,2*radius});
 auto bounds=m.chart.grow(-unit);
 auto freeAt=[&](Box b){
  if(b.x<bounds.x||b.end()>bounds.end()||b.y<bounds.y||b.bottom()>bounds.bottom())return false;
  for(auto& bb:blocked)if(overlaps(bb.grow(pen),b))return false;
  return true;
 };
 // Reserve every live marker first. Nearby players otherwise disappear behind
 // the arrow at the same scale used for a 400 m campus.
 for(auto& who:online::room.people){
  if(!who.id||(!who.visible&&who.id!=online::room.me))continue;
  if(who.id==online::room.me){labels.push_back({who.id,self,self,{}});continue;}
  V origin=m.plot(who.pose.p);
  float r=playerSpot+playerRim;
  V pt=origin;
  float preferred=(origin-self).len2()<.25f?Tau*who.id/online::capacity:atan2f((origin-self).x,(origin-self).y);
  for(int j=0;j<1+26*24;j++){
   int sample=(j-1)%24;
   float theta=preferred+(sample%2?-1:1)*((sample+1)/2)*Tau/24;
   pt=origin+face(theta)*(j?unit*(1+(j-1)/24):0);
   Box b{pt.x-r,pt.y-r,2*r,2*r};
   if(freeAt(b)){blocked.push_back(b);break;}
  }
  labels.push_back({who.id,origin,pt,{}});
 }
 // Give each name its nearest free rectangle. Keep the true position at the
 // end of a thin leader, including where two or more players overlap.
 for(auto& badge:labels){
  V dot=badge.point;
  float w=plateWidth(online::room.people[badge.id].name);
  float cost=1e9f;
  for(float y=bounds.y;y+tagH<=bounds.bottom();y+=tagH+unit){
   for(float x=bounds.x;x+w<=bounds.end();x+=related){
    Box b{x,y,w,tagH};
    float d=sq(b.cy()-dot.y)+sq(b.cx()-dot.x)*.8f;
    if(d>=cost||b.grow(marker).contains(dot.x,dot.y)||!freeAt(b))continue;
    badge.label=b;cost=d;
   }
  }
  if(badge.label.w)blocked.push_back(badge.label);
 }
 return labels;
}
void mapPlayers(const MapLayout& m,V self){
 auto badges=locatePlayers(m,self);
 for(const auto& badge:badges){
  auto b=badge.label;
  if((badge.point-badge.original).len2()>sq(hair)){
   line(badge.original,badge.point,deep,pen,.8f);
   line(badge.original,badge.point,accent(badge.id),hair);
  }
  if(!b.w)continue;
  V anchor{std::clamp(badge.point.x,b.x,b.end()),std::clamp(badge.point.y,b.y,b.bottom())};
  line(badge.point,anchor,deep,bold);line(badge.point,anchor,accent(badge.id),hair);
 }
 for(const auto& badge:badges){
  const auto& p=online::room.people[badge.id];
  V a=badge.point;
  if(p.id!=online::room.me){
   circle(a.x,a.y,playerSpot+pen,deep);
   circle(a.x,a.y,playerSpot,accent(p.id));
   arrow(a.x,a.y,p.pose.facing,unit,deep);
  }
  if(badge.label.w)plate(badge.label,p.id,p.name);
 }
}
void mapPanel(){
 MapLayout m;auto b=m.chart;
 paperPage(m.page);
 if(!keyboard)hover=m.target(mouseX,mouseY);
 int selected=keyboard?focus:hover;
 glEnable(GL_TEXTURE_2D);glBindTexture(GL_TEXTURE_2D,scene.map.col);color(white);
 glBegin(GL_QUADS);
 for(int k:{0,1,3,2}){
  float dx=b.w*(k&1?.5f:-.5f),dy=b.h*(k&2?.5f:-.5f);
  mapVertex({dx*mapSpan/b.h,158-dy*mapSpan/b.h},b.cx()+dx,b.cy()+dy);
 }
 glEnd();glDisable(GL_TEXTURE_2D);
 float nx=b.x+margin,ny=b.y+margin;
 circle(nx,ny,pad,deep,.93f);text(L"N",nx,ny-small,tiny,white,true,.5f);
 arrow(nx,ny+small,0,small,yellow);
 // Draw leaders first, so the pins are always legible.
 for(int i=0;i<nSpots;i++){
  auto p=m.pin(i),a=m.anchor(i);
  bool on=selected==i;
  line(a,p,white,unit,.95f);line(a,p,on?sea:ink,pen);
  circle(a.x,a.y,unit+hair,white);circle(a.x,a.y,bold,ink);
 }
 V here=m.plot(parent==Mode::Entry?spots[coverSpots[cover]].spawn:player.p);
 float yaw=parent==Mode::Entry?spots[coverSpots[cover]].yaw:player.yaw;
 for(int i=0;i<nSpots;i++){
  V p=m.pin(i);bool on=selected==i;
  // Preserve the station ID if the player happens to stand under the label.
  bool under=(p-here).len()<marker+pinR+unit;
  float r=on?pinHot:pinR;
  circle(p.x,p.y+pen,r+bold,shadow,.36f);
  circle(p.x,p.y,r+pen,on?yellow:white);
  circle(p.x,p.y,r,under?yellow:on?sea:deep);
  text(codeFor(i),p.x,p.y,i>=10?tiny:label,under?ink:white,true,.5f);
 }
 // A moving arrow remains visible without overwriting the floor label.
 V at=here;
 for(int i=0;i<nSpots;i++){
  V p=m.pin(i),d=here-p;
  float dist=pinHot+marker+unit;
  if(d.len()>=dist)continue;
  float best=1e9f;
  for(int j=0;j<32;j++){
   V q=p+face(j*Tau/32)*dist;
   if(!b.grow(-marker).contains(q.x,q.y))continue;
   bool free=true;for(int k=0;k<nSpots;k++)if(k!=i&&(m.pin(k)-q).len()<dist)free=false;
   if(free&&(q-here).len2()<best){at=q;best=(q-here).len2();}
  }
  break;
 }
 if((at-here).len()>hair)line(here,at,yellow,pen);
 if(online::room.live())mapPlayers(m,at);
 circle(at.x,at.y,marker+bold,white);
 circle(at.x,at.y,marker+hair,deep);arrow(at.x,at.y,yaw,marker-hair,yellow);
 float x=m.left,y=m.top,w=m.col*2+gap;
 text(L"校园地图",x,y+air,title,ink,true);
 if(online::room.live())text(std::to_wstring(online::room.count())+L" 人在线",x+air*4,y+air,body,sea,true);
 Box back=m.back();if(selected==nSpots)rounded(back,rSmall,foam);
 key(L"Esc",back.x+pad,back.cy(),hit);text(L"返回",back.x+shortcut,back.cy(),body,sea,true);
 ruleAt(x,y+air*2-small,w);
 text(L"校园地标",x,y+air*2+gap,body,sea,true);
 text(L"取景点",x+m.col+gap,y+air*2+gap,body,sea,true);
 for(int i=0;i<nSpots;i++){
  auto r=m.rowAt(i);bool on=i==selected;
  if(on)rounded(r,rSmall,sea);
  key(codeFor(i),r.x+inset,r.cy(),keyWidth,on);
  text(spots[i].title,r.x+sectionGap,r.cy(),body,on?white:ink,true);
  if(on)iconAt(Glyph::Forward,r.end()-gap,r.cy(),iconSmall,white);
 }
 // Line drawing in the unoccupied part of the shorter column.
 building(m.rowAt(10).x+small,m.rowAt(9).bottom()-gap,m.col-group);
 float footer=m.rowAt(9).bottom()+pad;
 ruleAt(x,footer,w);
 float yy=footer+margin;
 circle(x+group,yy,group,deep);
 arrow(x+group,yy,yaw,marker,yellow);
 text(parent==Mode::Entry?L"出发点":L"当前位置",x+air,yy,label,mutedInk);
 text(parent==Mode::Entry?spots[coverSpots[cover]].title:location(),x+air*3,yy,body,ink,true);
 text(L"点击图钉或地点前往",x+w,yy,label,mutedInk,false,1);
}

