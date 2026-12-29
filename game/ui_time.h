#pragma once
// Included inside hud. A low dock leaves the actual scene exposed for live
// preview. Its hit areas and all artwork use the same logical coordinates.
struct TimeLayout{
 Box page{(W-pageW)*.5f,H-edge-timePageH,pageW,timePageH};
 Box back()const{return {page.end()-pad-timeBackW,page.y+group,timeBackW,hit};}
 Box toggle()const{return {back().x-group-timeActionW,back().y,timeActionW,hit};}
 Box rate()const{return {toggle().x-related-timeRateW,back().y,timeRateW,hit};}
 Box adjust(bool plus)const{
  return {plus?page.end()-inset-hit:page.x+inset,page.y+timeRowY-hit*.5f,hit,hit};
 }
 Box rail()const{
  auto a=adjust(false),b=adjust(true);
  return {a.end()+pad,a.y,b.x-a.end()-2*pad,hit};
 }
 Box preset(int i)const{
  float w=(page.w-inset*2-related*3)/4;
  return {page.x+inset+i*(w+related),page.bottom()-pad-hit,w,hit};
 }
};
void timeSlider(const TimeLayout& m){
 auto track=m.rail();
 float y=track.cy();
 for(bool plus:{false,true}){
  auto b=m.adjust(plus);
  bool selected=!draggingTime&&hot(plus?timeUp:timeDown,b);
  circle(b.cx(),y,icon,selected?sea:ice);
  loop(b.cx(),y,icon,selected?sea:keyEdge,hair);
  iconAt(plus?Glyph::Plus:Glyph::Minus,b.cx(),y,iconLarge,selected?white:sea);
 }
 constexpr u32 stops[]={nightBlue,blueHour,apricot,daylightBlue,noonGold,daylightBlue,apricot,duskViolet,nightBlue};
 for(float x:{track.x,track.end()})circle(x,y,timeBandH*.5f,nightBlue);
 glBegin(GL_QUAD_STRIP);
 for(int i=0;i<=8;i++){
  float x=track.x+track.w*i/8;
  color(stops[i]);
  glVertex2f(x,y-timeBandH*.5f);glVertex2f(x,y+timeBandH*.5f);
 }
 glEnd();
 for(int i=0;i<=24;i++){
  float x=track.x+track.w*i/24;
  bool major=!(i%6);
  line({x,y+small},{x,y+small+(major?small:unit)},major?mutedInk:rule,major?pen:hair);
  if(major){
   const wchar_t* ticks[]={L"00:00",L"06:00",L"12:00",L"18:00",L"23:59"};
   text(ticks[i/6],x,m.page.y+timeLabelY,tiny,mutedInk,true,.5f);
  }
 }
 float x=track.x+track.w*campusTime.fraction();
 bool selected=draggingTime||hot(timeRail,{track.x-thumbR,track.y,track.w+2*thumbR,track.h});
 if(selected)circle(x,y,thumbR+small,teal,.16f);
 circle(x,y,thumbR+pen,paper);
 circle(x,y,thumbR,deep);
 circle(x,y,thumbR-bold,draggingTime?yellow:white);
 if(draggingTime)hover=timeRail;
}
void timePage(){
 TimeLayout m;auto page=m.page,rate=m.rate(),pause=m.toggle(),back=m.back();
 rounded({page.x,page.y+small,page.w,page.h},rLarge,shadow,.31f);
 rounded(page,rLarge,paper);
 auto choose=[](int id,Box b){return !draggingTime&&hot(id,b);};
 float y=back.cy(),x=page.x+inset;
 iconAt(Glyph::Clock,x+related,y,iconLarge,sea);
 text(L"校园时间",x+keyWidth,y,item,ink,true);
 if(online::room.live())text(L"仅自己",rate.x-group,y,tiny,mutedInk,false,1);
 text(campusTime.display(),x+keyWidth+timeDigitsW,y,title,sea,true);
 bool speedHot=choose(timeRate,rate);
 rounded(rate,rSmall,speedHot?foam:ice);
 text(L"一天 "+std::to_wstring(campusTime.period())+L" 分钟",rate.cx()-small,y,body,sea,true,.5f);
 iconAt(Glyph::Forward,rate.end()-gap,y,icon,sea);
 bool pauseHot=choose(timeToggle,pause);
 rounded(pause,rSmall,pauseHot?deep:sea);
 iconAt(campusTime.paused?Glyph::Play:Glyph::Pause,pause.x+pad,y,icon,white);
 text(campusTime.paused?L"恢复时间":L"暂停时间",pause.x+margin,y,body,white,true);
 if(choose(timeBack,back))rounded(back,rSmall,foam);
 key(L"Esc",back.x+pad,y,hit);
 text(L"返回",back.x+shortcut,y,body,sea,true);
 timeSlider(m);
 const wchar_t* names[]={L"清晨",L"正午",L"傍晚",L"夜晚"};
 for(int i=0;i<4;i++){
  auto b=m.preset(i);
  bool over=choose(timePreset+i,b),on=campusTime.value()==CampusClock::presets[i];
  rounded(b,rSmall,on?sea:over?foam:ice);
  CampusClock clock;clock.set(CampusClock::presets[i]);
  text(names[i],b.cx()-inset,b.cy(),body,on?white:ink,true,.5f);
  text(clock.display(),b.cx()+compactKey,b.cy(),label,on?white:sea,true,.5f);
 }
}
