#pragma once
#include "base.h"

// The campus clock belongs to the local player, independent of avatar time,
// network ticks and the cover camera. One real second per campus minute by default.
struct CampusClock {
 static constexpr int day=24*60;
 static constexpr int periods[]={24,60,6};
 static constexpr int presets[]={6*60+20,12*60,17*60+40,21*60};
 double minute=9*60+30;
 int rate=0;
 bool paused=false;
 unsigned revision=0,seeks=0;
 int value()const{return int(minute);}
 int period()const{return periods[rate];}
 void set(int at){
  double next=(at%day+day)%day;
  if(minute==next)return;
  minute=next;
  ++revision;++seeks;
 }
 void slide(float fraction){set(int(lroundf(sat(fraction)*(day-1))));}
 float fraction()const{return sat(float(minute)/(day-1));}
 void toggle(){paused=!paused;++revision;}
 void advance(double seconds){
  if(!paused&&seconds>0.)minute=std::fmod(minute+seconds*24./period(),double(day));
 }
 wstring display()const{
  wchar_t digits[8];
  swprintf(digits,8,L"%02d:%02d",value()/60,value()%60);
  return digits;
 }
 float hoist()const{return ease((solar().z+.008f)/.052f);}
 V solar()const{
  // A stylised equinox. +X is east, the gate faces south (-Y).
  double a=(minute-360.)*(6.283185307179586/day);
  float s=float(sin(a));
  return {float(cos(a)),-.57357644f*s,.81915204f*s};
 }
} campusTime;

struct Daylight {
 V solar;
 float flag;
 V key=solar.z>=0?solar:-solar;
 float daylight=ease((solar.z+.164f)/.378f);
 float evening=1.f-ease((solar.z+.123f)/.217f);
 float gold=1.f-ease(fabsf(solar.z-.045f)/.313f);
 V ambient=mix(V{.198f,.241f,.357f},V{.72f,.816f,.951f},daylight);
 V direct=mix(V{.643f,.551f,.411f},V{.98f,.464f,.19f},gold);
 V horizon=mix(V{.139f,.172f,.26f},V{.81f,.919f,.987f},daylight);
 V zenith=mix(V{.02f,.043f,.113f},V{.164f,.434f,.739f},daylight);
 explicit Daylight(const CampusClock& clock=campusTime):solar(clock.solar()),flag(clock.hoist()){
  ambient=mix(ambient,V{.74f,.678f,.677f},gold*.676f);
  horizon=mix(horizon,V{1.06f,.633f,.382f},gold*.79f);
  zenith=mix(zenith,V{.166f,.26f,.535f},gold*.58f);
  direct=solar.z>0?direct*ease(solar.z/.157f):
        V{.102f,.138f,.218f}*ease(-solar.z/.24f);
 }
 void set(Program& shader)const{
  shader.set("hoist",flag);
  shader.set("sun",key);
  shader.set("solar",solar);
  shader.set("ambientTint",ambient);
  shader.set("keyTint",direct);
  shader.set("horizon",horizon);
  shader.set("zenith",zenith);
  shader.set("phase",V{daylight,evening,gold});
 }
};

// Each 6 m square contains only lights whose sphere intersects it. Adjacent
// cells give identical results at their boundary because the falloff reaches
// zero at the lamp radius. No per-frame CPU sorting or nearest-light popping.
struct LightGrid {
 static constexpr int cols=64,rows=80,span=6;
 struct Lamp {V center;float reach;V color;float aim;};
 static_assert(sizeof(Lamp)==32);
 GLuint data=0;
 int count=0;
 void init(const string& bytes){
  if(bytes.empty()||bytes.size()%sizeof(Lamp))fail("Invalid campus lights");
  count=int(bytes.size()/sizeof(Lamp));
  vector<vector<Lamp>> tiles(cols*rows);
  size_t limit=1;
  for(int i=0;i<count;i++){
   Lamp lamp;memcpy(&lamp,bytes.data()+sizeof(Lamp)*i,sizeof(Lamp));
   if(!(lamp.reach>0&&lamp.reach<256))fail("Invalid light range");
   for(int y=0;y<rows;y++)for(int x=0;x<cols;x++){
    V d=lamp.center-V{float(x*span-189),float(y*span-81),0};
    if(sq(max(0.f,fabsf(d.x)-3))+sq(max(0.f,fabsf(d.y)-3))>=sq(lamp.reach))continue;
    auto& tile=tiles[y*cols+x];tile.push_back(lamp);limit=max(limit,tile.size());
   }
  }
  int stride=int(limit)*2+1;
  vector<float> grid(4*stride*rows*cols);
  for(size_t i=0;i<tiles.size();i++){
   auto ptr=grid.data()+i*stride*4;
   auto& tile=tiles[i];*ptr=float(tile.size());
   if(!tile.empty())memcpy(ptr+4,tile.data(),tile.size()*sizeof(Lamp));
  }
  glGenTextures(1,&data);bind(5,data);
  glTexImage2D(GL_TEXTURE_2D,0,GL_RGBA32F,stride,rows*cols,0,GL_RGBA,GL_FLOAT,grid.data());
  glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MIN_FILTER,GL_NEAREST);
  glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MAG_FILTER,GL_NEAREST);
  glActiveTexture(GL_TEXTURE0);
  logline("Campus luminaires %d, max per cell %zu",count,limit);
 }
};
