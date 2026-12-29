#pragma once
// Inside hud. The cover, name field and skin selector share the same left margin.
void portrait(int skin,float x,float y,float radius,u32 background,float alpha=1){
 circle(x,y,radius,background,alpha);
 glEnable(GL_TEXTURE_2D);glBindTexture(GL_TEXTURE_2D,scene.portraits[skin].col);
 color(white,alpha);glBegin(GL_TRIANGLE_FAN);
 glTexCoord2f(.5f,.5f);glVertex2f(x,y);
 for(int i=0;i<=64;i++){
  float t=i*Tau/64,c=cosf(t),s=sinf(t);
  glTexCoord2f(.5f+.5f*c,.5f-.5f*s);glVertex2f(x+c*radius,y+s*radius);
 }
 glEnd();glDisable(GL_TEXTURE_2D);
}

void editBox(compose::Field& e,Box box,const wchar_t* hint,int size,bool dark=false){
 u32 fg=dark?white:ink;
 wstring before=e.value.substr(0,e.caret),pre=e.preedit,after=e.value.substr(e.caret);
 float base=measure(before,size),inputW=measure(pre,size);
 float caret=base+inputW;
 float x=box.x-max(0.f,caret+unit-box.w),y=box.cy();
 glEnable(GL_SCISSOR_TEST);
 glScissor(int(box.x*scale),int((H-box.bottom())*scale),int(box.w*scale),int(box.h*scale));
 if(e.anchor!=e.caret){
  float a=measure(e.value.substr(0,e.begin()),size);
  float w=measure(e.selected(),size);
  rect({x+a,y-body,w,body*2.f},dark?sea:mint,.62f);
 }
 if(e.value.empty()&&pre.empty())text(hint,x+unit,y,size,dark?chatNote:mutedInk,false,0,.79f);
 if(!before.empty())text(before,x-pen,y,size,fg);
 if(!pre.empty()){
  text(pre,x+base-pen,y,size,dark?yellow:sea);
  rect({x+base,y+size*.7f,inputW,pen},dark?yellow:sea);
 }
 if(!after.empty())text(after,x+caret-pen,y,size,fg);
 if(fmod(now()-e.blink,1.05)<.62||!pre.empty())
  rect({x+caret,y-size*.63f,pen,size*1.26f},dark?yellow:sea);
 glDisable(GL_SCISSOR_TEST);
 compose::imeAt={LONG((x+caret)*scale),LONG((y+size)*scale)};
}

struct SetupLayout{
 float x=tall?(W-setupW)*.5f:(side()-setupW)*.5f-small;
 float y=tall?sideTop()+(menuFoot-setupH)*.5f:(H-setupH)*.5f;
 Box back()const{return {x,y,setupY+small,hit};}
 Box choice(int i)const{return {x,y+setupY+menuStep+(choiceH+choiceGap)*i,setupW,choiceH};}
 Box field()const{return {x,y+setupY+air+pad,setupW,fieldH};}
 Box input()const{auto r=field();return {r.x+group,r.y,r.w-group*2-sectionGap,r.h};}
 Box chip(int i)const{return {x+(setupW-5*skinChip-4*skinGap)*.5f+i*(skinChip+skinGap),y+setupY+menuStep,skinChip,skinChip};}
 Box action()const{return {x,y+setupH-buttonH-pad,setupW,buttonH};}
 int backId()const{return mode==Mode::Name?1:mode==Mode::Skin?characterCount+1:2;}
};
constexpr int nameField=30;
void choiceButton(int id,Box b,Glyph glyph,const wstring& name,const wstring& desc,bool available=true){
 bool on=available&&hot(id,b);
 if(on)rounded({b.x,b.y+unit,b.w,b.h},rMid,shadow,.12f);
 rounded(b,rMid,on?sea:border);
 if(!on)rounded(b.grow(-hair),rMid-hair,available?white:ice);
 u32 titleColor=!available?mutedInk:on?white:ink;
 circle(b.x+margin,b.cy(),pad,on?deep:foam);
 iconAt(glyph,b.x+margin,b.cy(),iconLarge,on?yellow:sea);
 text(name,b.x+air+inset,b.cy()-related,lead,titleColor,true);
 text(desc,b.x+air+inset,b.cy()+group,label,on?white:mutedInk);
 if(available)iconAt(Glyph::Forward,b.end()-inset,b.cy(),icon,on?white:sea);
}
void setupPage(){
 using namespace compose;
 SetupLayout m;
 stationary();
 const bool loading=online::room.state==online::State::Joining;
 Box back=m.back();
 bool highlighted=hot(m.backId(),back);
 if(highlighted)rounded(back,rSmall,foam);
 iconAt(Glyph::Back,back.x+related,back.cy(),icon,sea);
 text(loading?L"取消":L"返回",back.x+pad,back.cy(),label,sea,true);
 key(L"Esc",back.end()-gap,back.cy(),hit);
 float x=m.x,y=m.y;
 if(mode==Mode::Choice)plane(x+setupW-inset,y+hit,air,-8);
 else{
  text(L"多人游戏",x+setupW,y+hit*.5f,label,sea,true,1);
  for(int i=0;i<3;i++)rounded({x+setupW-(3-i)*inset,y+hit,iconLarge,unit},pen,
          i<=(mode==Mode::Name?0:mode==Mode::Skin?1:2)?teal:border);
 }
 const wchar_t* heading=mode==Mode::Choice?L"选择模式":mode==Mode::Name?L"你的名字":
                        mode==Mode::Skin?L"选择形象":loading?L"正在连接":L"加入房间";
 text(heading,x,y+setupY,setupTitle,ink,true);
 if(mode==Mode::Choice){
  choiceButton(0,m.choice(0),Glyph::Person,L"单人游戏",L"独自漫游校园");
  choiceButton(1,m.choice(1),Glyph::Group,L"多人游戏",L"和朋友一起逛校园、聊天");
  auto area=spots[coverSpots[cover]].title;
  iconAt(Glyph::Pin,x+related,m.action().bottom()-unit,icon,sea);
  text(area,x+inset,m.action().bottom()-unit,body,sea,true);
 }else if(mode==Mode::Room){
  if(loading){
   auto r=m.choice(0);
   float dx=0;
   for(int i=0;i<3;i++){
    circle(x+small+dx,r.cy()+unit*sinf(clockUI*7-i),unit,sea);
    dx+=group;
   }
   text(L"正在进入校园…",x+menuStep,r.cy(),item,sea,true);
  }else{
   bool found=online::localHost.here.valid();
   choiceButton(0,m.choice(0),Glyph::Home,L"本机房间",found?L"进入这台电脑上运行的房间":L"请先启动外高服务器",found);
   choiceButton(1,m.choice(1),Glyph::Copy,L"粘贴邀请加入",L"先复制朋友发来的完整邀请");
   auto feedback=status();
   if(!feedback.empty())text(feedback,x,m.action().cy(),body,red,true);
   else{
    portrait(skin,x+group,m.action().cy(),group,foam);
    text(nickname.value,x+hit,m.action().cy(),body,ink,true);
    text(characterNames[skin],x+setupW,m.action().cy(),body,sea,true,1);
   }
  }
 }else{
  if(mode==Mode::Name){
   auto f=m.field();
   if(!keyboard&&f.contains(mouseX,mouseY))hover=nameField;
   rounded(f,rMid,sea);rounded(f.grow(-pen),rMid-pen,white);
   editBox(nickname,m.input(),L"输入昵称",lead);
   text(std::to_wstring(nickname.value.size())+L" / 12",f.end()-group,f.cy(),label,mutedInk,false,1);
   text(L"名字会显示在头顶、地图和聊天中",x,f.bottom()+inset,body,mutedInk);
   if(!status().empty())text(status(),x,f.bottom()+cap,body,red,true);
  }else{
   for(int i=0;i<characterCount;i++){
    auto c=m.chip(i);bool on=hot(i,c);
    if(i==skin||on)circle(c.cx(),c.cy(),skinChip*.5f,i==skin?sea:keyEdge);
    portrait(i,c.cx(),c.cy(),skinDisc,i==skin?deep:foam);
    if(i==skin){
     circle(c.end()-small,c.bottom()-small,related,sea);
     iconAt(Glyph::Check,c.end()-small,c.bottom()-small,iconSmall,white);
    }
   }
   float cy=m.chip(0).bottom()+menuStep;
   text(characterNames[skin],x+setupW*.5f,cy,title,ink,true,.5f);
   key(L"←",x+gap,cy,keyWidth);key(L"→",x+setupW-gap,cy,keyWidth);
   if(!keyboard&&fabsf(mouseY-cy)<pad){
    if(fabsf(mouseX-x-gap)<pad)hover=(skin+characterCount-1)%characterCount;
    if(fabsf(mouseX-(x+setupW-gap))<pad)hover=(skin+1)%characterCount;
   }
  }
  auto go=m.action();
  bool active=hot(mode==Mode::Skin?characterCount:0,go);
  rounded(go,rMid,active?deep:sea);
  text(mode==Mode::Skin?L"确认形象":L"下一步",go.cx(),go.cy(),lead,white,true,.5f);
  iconAt(Glyph::Forward,go.end()-inset,go.cy(),iconLarge,yellow);
 }
}

u32 accent(int slot){return playerColor[(slot-1)%online::capacity];}
void plate(Box b,int slot,const wstring& name,float opacity=1){
 rounded(b,tagR,deep,.87f*opacity);
 circle(b.x+tagPad+tagDot,b.cy(),tagDot,accent(slot),opacity);
 text(name,b.x+tagPad*2+tagDot,b.cy(),tagSize,white,true,0,opacity);
}
float plateWidth(const wstring& name){
 return raster(name,tagSize,true).w+tagPad*3+tagDot;
}
bool overlaps(Box b,Box c){
 return b.x<c.end()&&b.end()>c.x&&b.y<c.bottom()&&b.bottom()>c.y;
}
void heads(){
 if(!online::room.live())return;
 vector<Box> used;
 auto visible=scene.heads;
 std::sort(visible.begin(),visible.end(),[](auto& a,auto& b){return a.depth<b.depth;});
 for(auto& pt:visible){
  auto& p=online::room.people[pt.id];if(!p.id)continue;
  float w=plateWidth(p.name),x=pt.x*W,y=pt.y*H;
  Box b{std::clamp(x-w*.5f,small,W-small-w),y-tagRise-tagH,w,tagH};
  for(size_t i=0;i<used.size();){
   if(overlaps(b.grow(pen),used[i])){b.y=used[i].y-tagH-unit;i=0;}
   else i++;
  }
  if(b.y<small)continue;
  used.push_back(b);
  float alpha=ease((56.f-pt.depth)/10.f);
  if(y-b.bottom()>tagRise+small)line({x,y-unit},{b.cx(),b.bottom()},deep,hair,alpha*.5f);
  plate(b,p.id,p.name,alpha);
 }
}
