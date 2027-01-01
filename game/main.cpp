#include "scene.h"
#include "avatar.h"
#include "verify.h"
#include "hud.h"
extern "C" {
__declspec(dllexport) DWORD NvOptimusEnablement=1;
__declspec(dllexport) int AmdPowerXpressRequestHighPerformance=1;
}
HWND window=nullptr;
HDC dc=nullptr;
HGLRC context=nullptr;
int width=1600,height=900;
bool done=false;
LRESULT CALLBACK handle(HWND w,UINT msg,WPARAM wp,LPARAM lp);
void initWindow(HINSTANCE h){
 SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2);
 WNDCLASSW wc{};wc.style=CS_OWNDC|CS_HREDRAW|CS_VREDRAW;
 wc.lpfnWndProc=handle;wc.hInstance=h;wc.hCursor=LoadCursorW(nullptr,IDC_ARROW);
 wc.hIcon=LoadIconW(h,MAKEINTRESOURCEW(1));
 wc.lpszClassName=L"SMX_Waigao_01";RegisterClassW(&wc);
 RECT work{};SystemParametersInfoW(SPI_GETWORKAREA,0,&work,0);
 if(!testing){
  width=min(1920,int((work.right-work.left)*.825f));
  height=min(int(width*9/16),int((work.bottom-work.top)*.82f));
 }
 RECT r{0,0,width,height};AdjustWindowRect(&r,WS_OVERLAPPEDWINDOW,FALSE);
 int w=r.right-r.left,v=r.bottom-r.top;
 window=CreateWindowExW(0,wc.lpszClassName,gameTitle,WS_OVERLAPPEDWINDOW,
    (work.left+work.right-w)/2,(work.top+work.bottom-v)/2,w,v,nullptr,nullptr,h,nullptr);
 if(!window)fail("Window creation failed");
 dc=GetDC(window);PIXELFORMATDESCRIPTOR p={};p.nSize=sizeof(p);p.nVersion=1;
 p.dwFlags=PFD_DRAW_TO_WINDOW|PFD_DOUBLEBUFFER|PFD_SUPPORT_OPENGL;
 p.iPixelType=PFD_TYPE_RGBA;p.cColorBits=32;p.cDepthBits=24;
 int pf=ChoosePixelFormat(dc,&p);
 if(!pf||!SetPixelFormat(dc,pf,&p))fail("Unsupported pixel format");
 context=wglCreateContext(dc);if(!context||!wglMakeCurrent(dc,context))fail("Cannot start OpenGL");
 loadGL();
 if(swapInterval)swapInterval(testing?0:1);
}
void screenshot(int index){
 vector<u8> data(4*width*height);
 glReadBuffer(GL_BACK);
 glReadPixels(0,0,width,height,GL_BGRA,GL_UNSIGNED_BYTE,data.data());
 char name[256];snprintf(name,sizeof name,"work/play/screen%02d.bmp",index);
 FILE* out=fopen(name,"wb");if(!out)fail("Cannot save test frame");
 BITMAPFILEHEADER f{};BITMAPINFOHEADER h{};
 f.bfType=0x4D42;f.bfOffBits=sizeof(f)+sizeof(h);f.bfSize=f.bfOffBits+data.size();
 h.biSize=sizeof(h);h.biWidth=width;h.biHeight=height;h.biPlanes=1;h.biBitCount=32;h.biSizeImage=data.size();
 fwrite(&f,sizeof f,1,out);fwrite(&h,sizeof h,1,out);fwrite(data.data(),1,data.size(),out);fclose(out);
}
void render(float dt,bool snap){
 if(hud::onCover())hud::drawCover(width,height);
 else scene.draw(width,height,player.camera(dt,snap));
 hud::draw(width,height);
}
#include "input.h"
#include "testing.h"
#include "benchmark.h"
#include "ui_verify.h"
#include "daylight_verify.h"
#include "cloud_verify.h"
#include "grounds_verify.h"
#include "grove_verify.h"
#include "district_verify.h"
#include "street_verify.h"
#include "family_verify.h"
#include "online_verify.h"
#include "party_movie.h"
void validation(bool stress){
 motionCheck(stress);
 controlCheck();checkFrog();
 for(int i=0;i<nSpots;i++){
  player.warp(i);render(.016f,true);screenshot(i>=10?46+i-10:i==9?33:i+1);
 }
 player.warp(0);
 reviewFrames();player.warp(0);
 mode=Mode::Map;render(.016f,true);screenshot(13);
 mode=Mode::Pause;render(.016f,true);screenshot(14);mode=Mode::Walk;
 firstPerson=false;
 player.warp(0);render(.01f,true);screenshot(12);
 player.warp(0);player.yaw+=Pi;player.wantDist=player.dist=2.72f;render(.01f,true);screenshot(10);
 player.warp(0);
 glFinish();double t=now();
 for(int i=0;i<120;i++){
  player.update({true,false,false,false,true},1.f/60);render(1.f/60,i==0);SwapBuffers(dc);
  if(i==65)screenshot(11);
 }
 glFinish();logline("120 frames %.3fs, elapsed %.2fms/frame, GL %d",now()-t,(now()-t)*1000/120,glGetError());
}
int WINAPI wWinMain(HINSTANCE h,HINSTANCE,PWSTR cmd,int){
 testing=wcsstr(cmd,L"--test")!=nullptr;
 if(testing)report=_wfopen(L"work/play/test.txt",L"wb");
 if(testing&&(wcsstr(cmd,L"--bench")||wcsstr(cmd,L"--sky-bench"))){width=1920;height=1080;if(wcsstr(cmd,L"--1440")){width=2560;height=1440;}}
 if(testing&&wcsstr(cmd,L"--reference")){width=1440;height=1080;}
 double t=now();initWindow(h);scene.init();player.warp(0);hud::preloadWalk();
 if(testing&&wcsstr(cmd,L"--high"))scene.setQuality(Quality::High);
 if(testing&&wcsstr(cmd,L"--fast"))scene.setQuality(Quality::Fast);
 logline("Startup %.3f seconds",now()-t);
 if(testing){
  auto test=[&](const wchar_t* flag){return wcsstr(cmd,flag)!=nullptr;};
  if(test(L"--night"))campusTime.set(1260);
  if(test(L"--day-movie"))daylightMovie();
  else if(test(L"--cloud-movie"))cloudMovie();
  else if(test(L"--district-movie"))districtMovie();
  else if(test(L"--district"))districtCheck();
  else if(test(L"--grounds"))groundCheck();
  else if(test(L"--grove"))groveCheck();
  else if(test(L"--west"))westCheck();
  else if(test(L"--clouds"))cloudViews();
  else if(test(L"--cloud-check"))cloudCheck();
  else if(test(L"--sky-bench"))cloudBenchmark();
  else if(test(L"--reference"))referenceViews();
  else if(test(L"--lights"))daylightCheck();
  else if(test(L"--online"))nettest::onlineCheck(test(L"--public"));
  else if(test(L"--duo"))nettest::duo(test(L"--visitor"),test(L"--loopback"));
  else if(test(L"--party-movie"))nettest::movie();
  else if(test(L"--group"))nettest::groupCheck();
  else if(test(L"--family"))familyCheck();
  else if(test(L"--street"))streetCheck();
  else if(test(L"--preview"))uiPreview();
  else if(test(L"--ui"))uiCheck();
  else if(test(L"--bench"))benchmark(test(L"--third"));
  else if(test(L"--gates"))gateFrames();
  else if(test(L"--frog"))frogFrames();
  else if(test(L"--rig"))exportRig();
  else if(test(L"--tour"))tour();
  else if(test(L"--photos"))photoFrames();
  else if(test(L"--review"))reviewFrames();
  else validation(test(L"--stress"));
 }else play();
 wglMakeCurrent(nullptr,nullptr);wglDeleteContext(context);ReleaseDC(window,dc);DestroyWindow(window);
 if(testing)logline("total failures: %d",issues);
 if(report)fclose(report);
 return issues;
}
