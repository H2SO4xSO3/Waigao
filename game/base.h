#pragma once
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#ifndef _WIN32_WINNT
#define _WIN32_WINNT 0x0A00
#endif
#include <windows.h>
#include <winhttp.h>
#include <memory>
#include <deque>
#include <atomic>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <chrono>
#include <windowsx.h>
#include <shellapi.h>
#include <mmsystem.h>
#include <compressapi.h>
#include <GL/gl.h>
#include <GL/glext.h>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <cmath>
#include <algorithm>
#include <array>
#include <string>
#include <vector>
#include <map>
#include <utility>
#include <initializer_list>

using std::min;
using std::max;
using std::vector;
using std::string;
using std::wstring;
using u32=uint32_t;
using u8=uint8_t;
inline constexpr wchar_t gameTitle[]=L"外高";
constexpr float Pi=3.14159265359f, Tau=2*Pi;
float sq(float a){return a*a;}
float sat(float a){return std::clamp(a,0.f,1.f);}
float ease(float a){a=sat(a);return a*a*(3-2*a);}
float follow(float k,float dt){return 1-std::exp(-k*dt);}
float delta(float a,float b){return std::remainder(b-a,Tau);}
struct V {
 float x=0,y=0,z=0;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator-()const{return {-x,-y,-z};}
 V operator*(float t)const{return {x*t,y*t,z*t};}
 V operator/(float t)const{return (*this)*(1/t);}
 V& operator+=(V b){return *this=*this+b;}
 V& operator-=(V b){return *this=*this-b;}
 float len2()const{return x*x+y*y+z*z;}
 float len()const{return sqrtf(len2());}
 V unit()const{return *this/sqrtf(max(1e-15f,len2()));}
 V xy()const{return {x,y,0};}
};
const V up={0,0,1};
V face(float yaw){return {sinf(yaw),cosf(yaw),0};}
V right(float yaw){return {cosf(yaw),-sinf(yaw),0};}
V rotate(V a,float yaw){return right(yaw)*a.x+face(yaw)*a.y+up*a.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
float det(V a,V b){return a.x*b.y-a.y*b.x;}
V vmin(V a,V b){return {min(a.x,b.x),min(a.y,b.y),min(a.z,b.z)};}
V vmax(V a,V b){return {max(a.x,b.x),max(a.y,b.y),max(a.z,b.z)};}
template<class T>T mix(T a,T b,float t){return a+(b-a)*t;}
struct Affine{
 float a[3][4];
 V operator*(V p)const{
  V v;for(int j=0;j<3;j++)(&v.x)[j]=a[j][0]*p.x+a[j][1]*p.y+a[j][2]*p.z+a[j][3];return v;
 }
};
const Affine identity={{{1,0,0,0},{0,1,0,0},{0,0,1,0}}};
struct Mat{
 float a[4][4]={};
 void row(int i,V v,float w){a[i][0]=v.x;a[i][1]=v.y;a[i][2]=v.z;a[i][3]=w;}
 Mat operator*(const Mat& b)const{
  Mat m;for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int k=0;k<4;k++)m.a[i][j]+=a[i][k]*b.a[k][j];return m;
 }
};
Mat view(V from,V f,V r){
 Mat m; V u=cross(r,f);
 m.row(0,r,-dot(r,from));m.row(1,u,-dot(u,from));m.row(2,-f,dot(f,from));m.a[3][3]=1;return m;
}
struct Bounds {
 V lo{1e5f,1e5f,1e5f},hi{-1e5f,-1e5f,-1e5f};
 void grow(V p){lo=vmin(lo,p);hi=vmax(hi,p);}
};
struct Vertex {
 V p;
 int8_t nx,ny,nz,reserved;
 u8 r,g,b,kind;
};
static_assert(sizeof(Vertex)==20 && sizeof(Affine)==48);
struct Spot {const wchar_t *title; V spawn;float yaw;float pitch;};
constexpr Spot spots[]={
 {L"卓越广场",{-1.8f,7.4f,.08f},.027f,-.017f},
 {L"商贸路 · 校门",{-6.9f,-15.8f,.06f},.147f,.035f},
 {L"西教学楼",{-75.99f,65.45f,.31f},0,.095f},
 {L"东连廊 · 二层",{46.35f,93.35f,4.29f},Pi*.5f,.10f},
 {L"乒乓球场",{117.2f,92.7f,.07f},-Pi*.5f,.125f},
 {L"体育馆",{17.37f,118.08f,.014f},-67.1f*Pi/180,-.124f},
 {L"田径场",{143.45f,238,.07f},-.18f,.115f},
 {L"学生宿舍 · 西院",{-108.7f,225.85f,.08f},Pi*.5f,-.052f},
 {L"东教学楼 · 三层",{74.99f,27.4f,8.15f},0,.105f},
 {L"立德楼 · 正门",{1.26f,55.05f,.06f},-.05f,-.161f},
 {L"西连廊 · 外观",{-47.40f,119.42f,.01f},-120.40f*Pi/180,-.227f},
 {L"西连廊 · 二层",{-75.99f,99.46f,4.22f},0,.035f},
 {L"西连廊 · 三层",{-75.99f,99.46f,8.14f},0,.049f},
 {L"立德楼 · 西坡",{-2.75f,67.39f,1.127f},-76.f*Pi/180,.109f},
 {L"内院 · 卵石路",{-96.f,75.38f,.079f},Pi*.5f,-.077f},
 {L"内院 · 四层俯瞰",{-115.695f,76.5f,12.06f},91.61f*Pi/180,.292f},
 {L"西楼 · 回望广场",{-70.68f,76.55f,8.14f},120.93f*Pi/180,.117f}
};
const int nSpots=int(sizeof(spots)/sizeof(*spots));
enum class Quality{Fast,Standard,High};
Quality quality=Quality::Standard;
const wchar_t* profileName(){
 return quality==Quality::Fast?L"流畅":quality==Quality::Standard?L"均衡":L"精细";
}
bool testing=false;
FILE *report=nullptr;
void logline(const char* format,...){
 if(!report)return;
 va_list arg;va_start(arg,format);vfprintf(report,format,arg);va_end(arg);
 fputc('\n',report);fflush(report);
}
[[noreturn]] void fail(string message){
 logline("ERROR %s",message.c_str());
 if(!testing){
  const int len=MultiByteToWideChar(CP_ACP,0,message.c_str(),-1,nullptr,0);
  wstring detail(len,L'\0');
  if(len)MultiByteToWideChar(CP_ACP,0,message.c_str(),-1,detail.data(),len);
  MessageBoxW(nullptr,detail.c_str(),gameTitle,MB_ICONERROR);
 }
 ExitProcess(1);
}
double now(){
 static double freq=[](){LARGE_INTEGER n;QueryPerformanceFrequency(&n);return double(n.QuadPart);}();
 LARGE_INTEGER t;QueryPerformanceCounter(&t);return t.QuadPart/freq;
}
struct Reader{
 const u8* p;size_t n;
 const u8* take(size_t k){if(k>n)fail("Invalid game data");p+=k;n-=k;return p-k;}
 u32 get(){u32 v;memcpy(&v,take(4),4);return v;}
};
using Bytes=vector<u8>;
Bytes readfile(const wchar_t* name,bool packaged=false){
 FILE* f=_wfopen(name,L"rb");if(!f)fail("Cannot open data file");
 fseek(f,0,SEEK_END);long size=ftell(f);int start=0;u32 header[3]={};
 if(packaged&&size>12){
  fseek(f,-12,SEEK_END);
  if(fread(header,4,3,f)!=3||header[2]!=0x33475743){fclose(f);return {};}
  start=size-12-header[0];size=header[0];if(start<0||header[1]>200000000)fail("Invalid archive");
 }
 fseek(f,start,SEEK_SET);Bytes b(size);if(fread(b.data(),1,size,f)!=size)fail("Incomplete data");fclose(f);
 if(!packaged)return b;
 Bytes raw(header[1]);DECOMPRESSOR_HANDLE hc=nullptr;SIZE_T decoded=0;
 if(!CreateDecompressor(COMPRESS_ALGORITHM_XPRESS_HUFF,nullptr,&hc)||
    !Decompress(hc,b.data(),b.size(),raw.data(),raw.size(),&decoded)||decoded!=raw.size())fail("Could not decompress campus");
 CloseDecompressor(hc);return raw;
}
std::map<string,string> shaders;
Bytes getAssets(){
 wchar_t path[32768];GetModuleFileNameW(nullptr,path,32768);
 Bytes file=readfile(path,true);
 if(file.empty()){
  for(string s:{"world.vert","world.frag","cloud_noise.frag","cloud.frag","post.frag","glow.frag","map.frag","naiwa.mesh","family.mesh"}){
   auto b=readfile((L"game/"+wstring(s.begin(),s.end())).c_str());shaders[s]=string(b.begin(),b.end());
  }
  for(string s:{"lights.bin","surfaces.bin"}){
   auto b=readfile((L"work/play/"+wstring(s.begin(),s.end())).c_str());shaders[s]=string(b.begin(),b.end());
  }
  return readfile(L"work/play/world.bin");
 }
 Reader r={file.data(),file.size()};
 auto count=r.get();while(count--){
  auto n=r.get(),k=r.get();
  string name((char*)r.take(n),n);shaders[name]=string((char*)r.take(k),k);
 }
 memmove(file.data(),r.p,r.n);file.resize(r.n);
 return file;
}

