#pragma once
#include "base.h"
// Short original shoe impacts synthesized locally. No media files or mixer changes.
struct Steps{
 HWAVEOUT out=nullptr;
 WAVEHDR buffers[8]={};
 int16_t samples[8][5600]={};
 u32 state=31733;
 int index=0;
 float noise(){state=state*1664525u+1013904223u;return (float)(state>>8)*(2.f/16777216.f)-1;}
 void init(){
  WAVEFORMATEX fmt{WAVE_FORMAT_PCM,1,32000,64000,2,16,0};
  if(waveOutOpen(&out,WAVE_MAPPER,&fmt,0,0,CALLBACK_NULL)!=MMSYSERR_NOERROR){out=nullptr;return;}
  for(int i=0;i<8;i++){
   bool grass=i>=4;
   int n=5600;
   float flt=0,low=0,pitch=82+noise()*15;
   for(int j=0;j<n;++j){
    float t=j/32000.f,heel=max(0.f,t-.036f);
    float r=noise();flt+=.46f*(r-flt);low+=.13f*(flt-low);
    float impact=expf(-t*39)*min(1.f,t*630);
    float sole=expf(-heel*33)*min(1.f,heel*162);
    float a=(sinf((pitch+45*expf(-t*32))*Tau*t)*.57f+low*1.28f)*impact;
    a+=low*.71f*sole;
    float grit=(flt-low)*(.22f*impact+.15f*sole);
    if(grass){a*=.54f;grit+=flt*.37f*(impact+sole)*(.62f+.38f*sinf(t*475+noise()));}
    samples[i][j]=(int16_t)(std::clamp(a+grit,-1.f,1.f)*5200.f);
   }
   auto& h=buffers[i];h.lpData=(char*)samples[i];h.dwBufferLength=n*2;
   waveOutPrepareHeader(out,&h,sizeof h);
  }
 }
 void play(int surface){
  if(!out)return;
  auto& h=buffers[(index++%4)+(surface==3?4:0)];
  if((h.dwFlags&WHDR_PREPARED)&&!(h.dwFlags&WHDR_INQUEUE))waveOutWrite(out,&h,sizeof h);
 }
 void close(){
  if(!out)return;
  waveOutReset(out);
  for(auto& h:buffers)if(h.dwFlags&WHDR_PREPARED)waveOutUnprepareHeader(out,&h,sizeof h);
  waveOutClose(out);out=nullptr;
 }
} steps;
