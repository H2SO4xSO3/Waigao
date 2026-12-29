#pragma once
#include "compose.h"

// Keep the exact original turn rate when the displayed three-place value is unchanged.
struct MouseSensitivity {
 static constexpr float original=.00185f;
 static constexpr float unit=.070f*(Pi/180.f);
 // Retain the original track endpoints so every slider position maps as before.
 static constexpr float lower=.000066f*(Pi/180.f),upper=10.f*unit;
 float turn=original;
 bool editing=false;
 compose::Field draft{8};

 int milli(float speed)const{return int(std::lround(speed*1000.f/unit));}
 int milli()const{return milli(turn);}
 int minimum()const{return milli(lower);}
 int maximum()const{return milli(upper);}
 float rate(int value)const{
  return value==milli()?turn:std::clamp(value*unit*.001f,lower,upper);
 }
 void set(int value){turn=rate(value);}
 wstring display()const{
  wchar_t buf[16];
  int n=milli();
  swprintf(buf,16,L"%d.%03d",n/1000,n%1000);
  return buf;
 }
 // A quadratic track gives low-sensitivity players more room for fine control.
 float fraction()const{
  int preview=editing?parsed():-1;
  float speed=preview<0?turn:rate(preview);
  return sqrtf(sat((speed-lower)/(upper-lower)));
 }
 void slide(float f){
  auto speed=lower+sq(sat(f))*(upper-lower);
  set(milli(speed));
 }
 void begin(){
  editing=true;draft.value=display();
  draft.move(0);draft.move(draft.value.size(),true);
 }
 void insert(wstring text){
  for(auto& c:text){
   if(c==L','||c==L'，'||c==L'。')c=L'.';
   if((c<L'0'||c>L'9')&&c!=L'.')return;
  }
  auto next=draft.value;
  next.replace(draft.begin(),draft.end()-draft.begin(),text);
  auto point=next.find(L'.');
  if(next.size()>draft.limit||point!=next.rfind(L'.'))return;
  draft.insert(text);
 }
 // Parse decimal input without relying on the OS locale or accepting exponents.
 int parsed()const{
  int whole=0,decimal=0,place=100;
  bool point=false;
  for(auto c:draft.value){
   if(c==L'.'){point=true;continue;}
   if(!point){whole=whole*10+(c-L'0');if(whole>maximum()/1000)return -1;}
   else{
    if(!place)return -1;
    decimal+=(c-L'0')*place;place/=10;
   }
  }
  int n=whole*1000+decimal;
  return n>=minimum()&&n<=maximum()?n:-1;
 }
 bool finish(bool apply){
  if(apply){
   int n=parsed();
   if(n<0)return false;
   set(n);
  }
  editing=false;draft.clear();return true;
 }
} sensitivity;
