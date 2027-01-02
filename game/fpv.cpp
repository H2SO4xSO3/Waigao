// Offline camera for the native campus renderer. No gameplay hooks or UI.
// Build this translation unit instead of main.cpp when filming a flight.
#define wWinMain campusInteractiveMain
#include "main.cpp"
#undef wWinMain

namespace flight {
struct Shutter {
 Target sum;
 Program add, finish;
 GLuint back=0;

 void init(){
  // Average actual sub-frame exposures in linear light. Each sample already
  // has the game's sky, lighting, foliage, depth, MSAA and post-processing.
  const string quad=R"(#version 430
void main(){
 vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
 gl_Position=vec4(p,0.,1.);
})";
  add.build(quad,R"(#version 430
uniform sampler2D src;
out vec4 pixel;
void main(){
 vec3 c=texelFetch(src,ivec2(gl_FragCoord.xy),0).rgb;
 pixel=vec4(pow(c,vec3(2.2)),1.);
})");
  finish.build(quad,R"(#version 430
uniform sampler2D src;
out vec4 pixel;
void main(){
 vec4 c=texelFetch(src,ivec2(gl_FragCoord.xy),0);
 pixel=vec4(pow(c.rgb/max(c.a,1.),vec3(1./2.2)),1.);
})");
  glActiveTexture(GL_TEXTURE0);
  sum.init(width,height,1,false,GL_RGBA16F,true);
  glBindFramebuffer(GL_FRAMEBUFFER,0);
  back=texture(width,height);
 }
 void blend(int index,int count){
  if(count==1)return;
  glReadBuffer(GL_BACK);bind(0,back);
  glCopyTexSubImage2D(GL_TEXTURE_2D,0,0,0,0,0,width,height);
  glBindVertexArray(scene.empty);
  sum.use();
  if(index){glEnable(GL_BLEND);glBlendFunc(GL_ONE,GL_ONE);}
  add.use();add.set("src",0);
  glDrawArrays(GL_TRIANGLES,0,3);
  glDisable(GL_BLEND);
  glBindFramebuffer(GL_FRAMEBUFFER,0);
  if(index+1==count){
   finish.use();finish.set("src",0);bind(0,sum.col);
   glDrawArrays(GL_TRIANGLES,0,3);
  }
  glBindVertexArray(0);glUseProgram(0);
 }
};

// Hidden movie windows can exceed the workstation's display size. Win32
// normally clamps regular windows to a monitor's maximum tracking size.
LRESULT CALLBACK filmWindow(HWND hwnd,UINT msg,WPARAM wp,LPARAM lp){
 if(msg==WM_GETMINMAXINFO){
  auto limits=reinterpret_cast<MINMAXINFO*>(lp);
  limits->ptMaxTrackSize={8192,8192};limits->ptMaxSize={8192,8192};
  return 0;
 }
 return handle(hwnd,msg,wp,lp);
}

void record(){
 int frames,limit;
 if(scanf("%d%d%d%d",&width,&height,&frames,&limit)!=4||
    width<320||width>7680||height<180||height>4320||
    frames<1||frames>36000||limit<1||limit>64)fail("Invalid flight header");
 const int w=width,h=height;
 initWindow(GetModuleHandleW(nullptr));scene.init();scene.setQuality(Quality::High);
 SetWindowLongPtrW(window,GWLP_WNDPROC,reinterpret_cast<LONG_PTR>(filmWindow));
 SetWindowLongPtrW(window,GWL_STYLE,WS_POPUP);
 SetWindowPos(window,nullptr,0,0,w,h,SWP_NOACTIVATE|SWP_FRAMECHANGED|SWP_NOZORDER);
 RECT r{};GetClientRect(window,&r);
 logline("Buffer %d x %d client %ld x %ld",width,height,r.right,r.bottom);
 if(width!=w||height!=h||r.right!=w||r.bottom!=h)fail("Incorrect client size");
 firstPerson=true;hideHud=true;muted=true;mode=Mode::Walk;
 Shutter shutter;
 if(limit>1)shutter.init();
 vector<u8> pixels(4*width*height);
 const HANDLE pipe=GetStdHandle(STD_OUTPUT_HANDLE);
 const double start=now();
 for(int i=0;i<frames;i++){
  double minute;int samples;
  if(scanf("%lf%d",&minute,&samples)!=2||!(minute>=0&&minute<1440)||samples<1||samples>limit)
   fail("Invalid flight time or sample count");
  campusTime.minute=minute;
  for(int j=0;j<samples;j++){
   float t,yaw,pitch,bank,fov,dx,dy;
   V eye;
   if(scanf("%f%f%f%f%f%f%f%f%f%f",&t,&eye.x,&eye.y,&eye.z,&yaw,&pitch,&bank,&fov,&dx,&dy)!=10||
      !std::isfinite(t+eye.x+eye.y+eye.z+yaw+pitch+bank+dx+dy)||!(fov>1&&fov<150))
    fail("Invalid camera sample");
   V forward=face(yaw)*cosf(pitch)+up*sinf(pitch),flat=right(yaw);
   V axis=flat*cosf(bank)-cross(flat,forward)*sinf(bank);
   player.p=eye-up*1.68f;player.clock=t;player.pitch=0;
   scene.draw(width,height,{eye,forward,axis,1.f/tanf(fov*Pi/360),0,false},dx*2/width,dy*2/height);
   shutter.blend(j,samples);
  }
  sendFrame(pixels,pipe);
  if(glGetError()!=GL_NO_ERROR)fail("OpenGL capture error");
  if(i==0||(i+1)%60==0||i+1==frames)
   logline("FPV %d/%d %.2fs %.2f game minutes",i+1,frames,now()-start,minute);
 }
 wglMakeCurrent(nullptr,nullptr);wglDeleteContext(context);
 ReleaseDC(window,dc);DestroyWindow(window);
}
} // namespace flight

int main(){
 testing=true;report=stderr;
 flight::record();
 return 0;
}
