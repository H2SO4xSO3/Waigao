#pragma once
#include "base.h"
using SwapProc=BOOL (WINAPI*)(int);
SwapProc swapInterval=nullptr;
PFNGLCLIPCONTROLPROC glClipControl=nullptr;
PFNGLGENBUFFERSPROC glGenBuffers;
PFNGLBINDBUFFERPROC glBindBuffer;
PFNGLBUFFERDATAPROC glBufferData;
PFNGLBUFFERSUBDATAPROC glBufferSubData;
PFNGLGENVERTEXARRAYSPROC glGenVertexArrays;
PFNGLBINDVERTEXARRAYPROC glBindVertexArray;
PFNGLENABLEVERTEXATTRIBARRAYPROC glEnableVertexAttribArray;
PFNGLVERTEXATTRIBPOINTERPROC glVertexAttribPointer;
PFNGLVERTEXATTRIBDIVISORPROC glVertexAttribDivisor;
PFNGLDRAWARRAYSINSTANCEDPROC glDrawArraysInstanced;
PFNGLDRAWARRAYSINSTANCEDBASEINSTANCEPROC glDrawArraysInstancedBaseInstance;
PFNGLCREATESHADERPROC glCreateShader;
PFNGLSHADERSOURCEPROC glShaderSource;
PFNGLCOMPILESHADERPROC glCompileShader;
PFNGLGETSHADERIVPROC glGetShaderiv;
PFNGLGETSHADERINFOLOGPROC glGetShaderInfoLog;
PFNGLDELETESHADERPROC glDeleteShader;
PFNGLCREATEPROGRAMPROC glCreateProgram;
PFNGLDELETEPROGRAMPROC glDeleteProgram;
PFNGLFRAMEBUFFERTEXTURELAYERPROC glFramebufferTextureLayer;
PFNGLATTACHSHADERPROC glAttachShader;
PFNGLLINKPROGRAMPROC glLinkProgram;
PFNGLGETPROGRAMIVPROC glGetProgramiv;
PFNGLGETPROGRAMINFOLOGPROC glGetProgramInfoLog;
PFNGLUSEPROGRAMPROC glUseProgram;
PFNGLGETUNIFORMLOCATIONPROC glGetUniformLocation;
PFNGLUNIFORM1FPROC glUniform1f;
PFNGLUNIFORM1IPROC glUniform1i;
PFNGLUNIFORM3FPROC glUniform3f;
PFNGLUNIFORMMATRIX3FVPROC glUniformMatrix3fv;
PFNGLUNIFORMMATRIX4FVPROC glUniformMatrix4fv;
PFNGLACTIVETEXTUREPROC glActiveTexture;
PFNGLGENERATEMIPMAPPROC glGenerateMipmap;
PFNGLTEXIMAGE3DPROC glTexImage3D;
PFNGLGENRENDERBUFFERSPROC glGenRenderbuffers;
PFNGLBINDRENDERBUFFERPROC glBindRenderbuffer;
PFNGLRENDERBUFFERSTORAGEMULTISAMPLEPROC glRenderbufferStorageMultisample;
PFNGLFRAMEBUFFERRENDERBUFFERPROC glFramebufferRenderbuffer;
PFNGLDELETERENDERBUFFERSPROC glDeleteRenderbuffers;
PFNGLGENFRAMEBUFFERSPROC glGenFramebuffers;
PFNGLBINDFRAMEBUFFERPROC glBindFramebuffer;
PFNGLFRAMEBUFFERTEXTURE2DPROC glFramebufferTexture2D;
PFNGLCHECKFRAMEBUFFERSTATUSPROC glCheckFramebufferStatus;
PFNGLBLITFRAMEBUFFERPROC glBlitFramebuffer;
PFNGLDELETEFRAMEBUFFERSPROC glDeleteFramebuffers;
void loadGL(){
 logline("Graphics: %s / %s",glGetString(GL_RENDERER),glGetString(GL_VERSION));
 swapInterval=(SwapProc)wglGetProcAddress("wglSwapIntervalEXT");
 glClipControl=(PFNGLCLIPCONTROLPROC)wglGetProcAddress("glClipControl");
 auto get=[](const char* name){
  PROC p=wglGetProcAddress(name);
  if(!p)fail(string("OpenGL 4.3 required. Please check your graphics driver. Missing ")+name);
  return p;
 };
 glGenBuffers=(decltype(glGenBuffers))get("glGenBuffers");
 glBindBuffer=(decltype(glBindBuffer))get("glBindBuffer");
 glBufferData=(decltype(glBufferData))get("glBufferData");
 glBufferSubData=(decltype(glBufferSubData))get("glBufferSubData");
 glGenVertexArrays=(decltype(glGenVertexArrays))get("glGenVertexArrays");
 glBindVertexArray=(decltype(glBindVertexArray))get("glBindVertexArray");
 glEnableVertexAttribArray=(decltype(glEnableVertexAttribArray))get("glEnableVertexAttribArray");
 glVertexAttribPointer=(decltype(glVertexAttribPointer))get("glVertexAttribPointer");
 glVertexAttribDivisor=(decltype(glVertexAttribDivisor))get("glVertexAttribDivisor");
 glDrawArraysInstanced=(decltype(glDrawArraysInstanced))get("glDrawArraysInstanced");
 glDrawArraysInstancedBaseInstance=(decltype(glDrawArraysInstancedBaseInstance))get("glDrawArraysInstancedBaseInstance");
 glCreateShader=(decltype(glCreateShader))get("glCreateShader");
 glShaderSource=(decltype(glShaderSource))get("glShaderSource");
 glCompileShader=(decltype(glCompileShader))get("glCompileShader");
 glGetShaderiv=(decltype(glGetShaderiv))get("glGetShaderiv");
 glGetShaderInfoLog=(decltype(glGetShaderInfoLog))get("glGetShaderInfoLog");
 glDeleteShader=(decltype(glDeleteShader))get("glDeleteShader");
 glCreateProgram=(decltype(glCreateProgram))get("glCreateProgram");
 glDeleteProgram=(decltype(glDeleteProgram))get("glDeleteProgram");
 glFramebufferTextureLayer=(decltype(glFramebufferTextureLayer))get("glFramebufferTextureLayer");
 glAttachShader=(decltype(glAttachShader))get("glAttachShader");
 glLinkProgram=(decltype(glLinkProgram))get("glLinkProgram");
 glGetProgramiv=(decltype(glGetProgramiv))get("glGetProgramiv");
 glGetProgramInfoLog=(decltype(glGetProgramInfoLog))get("glGetProgramInfoLog");
 glUseProgram=(decltype(glUseProgram))get("glUseProgram");
 glGetUniformLocation=(decltype(glGetUniformLocation))get("glGetUniformLocation");
 glUniform1f=(decltype(glUniform1f))get("glUniform1f");
 glUniform1i=(decltype(glUniform1i))get("glUniform1i");
 glUniform3f=(decltype(glUniform3f))get("glUniform3f");
 glUniformMatrix3fv=(decltype(glUniformMatrix3fv))get("glUniformMatrix3fv");
 glUniformMatrix4fv=(decltype(glUniformMatrix4fv))get("glUniformMatrix4fv");
 glActiveTexture=(decltype(glActiveTexture))get("glActiveTexture");
 glTexImage3D=(decltype(glTexImage3D))get("glTexImage3D");
 glGenerateMipmap=(decltype(glGenerateMipmap))get("glGenerateMipmap");
 glGenRenderbuffers=(decltype(glGenRenderbuffers))get("glGenRenderbuffers");
 glBindRenderbuffer=(decltype(glBindRenderbuffer))get("glBindRenderbuffer");
 glRenderbufferStorageMultisample=(decltype(glRenderbufferStorageMultisample))get("glRenderbufferStorageMultisample");
 glFramebufferRenderbuffer=(decltype(glFramebufferRenderbuffer))get("glFramebufferRenderbuffer");
 glDeleteRenderbuffers=(decltype(glDeleteRenderbuffers))get("glDeleteRenderbuffers");
 glGenFramebuffers=(decltype(glGenFramebuffers))get("glGenFramebuffers");
 glBindFramebuffer=(decltype(glBindFramebuffer))get("glBindFramebuffer");
 glFramebufferTexture2D=(decltype(glFramebufferTexture2D))get("glFramebufferTexture2D");
 glCheckFramebufferStatus=(decltype(glCheckFramebufferStatus))get("glCheckFramebufferStatus");
 glBlitFramebuffer=(decltype(glBlitFramebuffer))get("glBlitFramebuffer");
 glDeleteFramebuffers=(decltype(glDeleteFramebuffers))get("glDeleteFramebuffers");
 GLint a=0,b=0;glGetIntegerv(GL_MAJOR_VERSION,&a);glGetIntegerv(GL_MINOR_VERSION,&b);
 if(a*10+b<43)fail("OpenGL 4.3 required. Please check your graphics driver.");
 if(a*10+b<45)glClipControl=nullptr;
}
struct Program{
 GLuint id=0;
 void build(const string& vs,const string& fs){
  id=glCreateProgram();
  auto compile=[&](const string& src,GLenum type){
   GLuint h=glCreateShader(type);
   const char* p=src.c_str();glShaderSource(h,1,&p,nullptr);glCompileShader(h);
   GLint ok;glGetShaderiv(h,GL_COMPILE_STATUS,&ok);
   if(!ok){char buf[8192]={};glGetShaderInfoLog(h,8191,nullptr,buf);fail(buf);}
   glAttachShader(id,h);glDeleteShader(h);
  };
  compile(vs,GL_VERTEX_SHADER);compile(fs,GL_FRAGMENT_SHADER);
  glLinkProgram(id);GLint ok;glGetProgramiv(id,GL_LINK_STATUS,&ok);
  if(!ok){char buf[8192]={};glGetProgramInfoLog(id,8191,nullptr,buf);fail(buf);}
 }
 GLint loc(const char* name){return glGetUniformLocation(id,name);}
 void use(){glUseProgram(id);}
 void set(const char* name,float v){glUniform1f(loc(name),v);}
 void set(const char* name,int v){glUniform1i(loc(name),v);}
 void set(const char* name,V v){glUniform3f(loc(name),v.x,v.y,v.z);}
 void set(const char* name,const Mat& m){glUniformMatrix4fv(loc(name),1,GL_TRUE,&m.a[0][0]);}
};
GLuint texture(int w,int h,GLint internal=GL_RGBA8,GLenum format=GL_RGBA,const void* data=nullptr,GLenum filter=GL_LINEAR){
 GLuint t;glGenTextures(1,&t);glBindTexture(GL_TEXTURE_2D,t);
 glTexImage2D(GL_TEXTURE_2D,0,internal,w,h,0,format,format==GL_DEPTH_COMPONENT?GL_FLOAT:GL_UNSIGNED_BYTE,data);
 glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MIN_FILTER,filter);glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MAG_FILTER,filter);
 glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_WRAP_S,GL_CLAMP_TO_EDGE);glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_WRAP_T,GL_CLAMP_TO_EDGE);
 return t;
}
void bind(int slot,GLuint tex){glActiveTexture(GL_TEXTURE0+slot);glBindTexture(GL_TEXTURE_2D,tex);}
void complete(){if(glCheckFramebufferStatus(GL_FRAMEBUFFER)!=GL_FRAMEBUFFER_COMPLETE)fail("Framebuffer initialization failed");}
struct Target{
 GLuint fb=0,col=0,z=0,aa=0,rc=0,rz=0;
 int w=0,h=0;
 void init(int width,int height,int samples=1,bool shadow=false,GLint format=GL_RGBA8,bool colorOnly=false){
  if(fb){
   glDeleteTextures(1,&col);glDeleteTextures(1,&z);glDeleteFramebuffers(1,&fb);
   glDeleteFramebuffers(1,&aa);glDeleteRenderbuffers(1,&rc);glDeleteRenderbuffers(1,&rz);
   *this={};
  }
  w=width;h=height;
  glGenFramebuffers(1,&fb);glBindFramebuffer(GL_FRAMEBUFFER,fb);
  if(shadow){
   glDrawBuffer(GL_NONE);glReadBuffer(GL_NONE);
  }else{
   col=texture(w,h,format);
   glFramebufferTexture2D(GL_FRAMEBUFFER,GL_COLOR_ATTACHMENT0,GL_TEXTURE_2D,col,0);
  }
  if(colorOnly){complete();return;}
  z=texture(w,h,shadow?GL_DEPTH_COMPONENT24:GL_DEPTH_COMPONENT32F,GL_DEPTH_COMPONENT,nullptr,shadow?GL_LINEAR:GL_NEAREST);
  if(shadow){
   glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_COMPARE_MODE,GL_COMPARE_REF_TO_TEXTURE);
   glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_COMPARE_FUNC,GL_LEQUAL);
  }
  glFramebufferTexture2D(GL_FRAMEBUFFER,GL_DEPTH_ATTACHMENT,GL_TEXTURE_2D,z,0);
  complete();
  if(samples>1){
   glGenFramebuffers(1,&aa);glBindFramebuffer(GL_FRAMEBUFFER,aa);
   auto rb=[&](GLuint& id,GLint format,GLenum dest){
    glGenRenderbuffers(1,&id);glBindRenderbuffer(GL_RENDERBUFFER,id);
    glRenderbufferStorageMultisample(GL_RENDERBUFFER,samples,format,w,h);
    glFramebufferRenderbuffer(GL_FRAMEBUFFER,dest,GL_RENDERBUFFER,id);
   };
   rb(rc,format,GL_COLOR_ATTACHMENT0);rb(rz,GL_DEPTH_COMPONENT32F,GL_DEPTH_ATTACHMENT);
   complete();
  }
 }
 void use(){glBindFramebuffer(GL_FRAMEBUFFER,aa?aa:fb);glViewport(0,0,w,h);}
 void resolve(){
  if(!aa)return;
  glBindFramebuffer(GL_DRAW_FRAMEBUFFER,fb);
  glBlitFramebuffer(0,0,w,h,0,0,w,h,GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT,GL_NEAREST);
 }
};
struct Plane{
 V n;float d;
};
struct Frustum{
 Plane planes[6];
 Frustum(const Mat& m){
  for(int i=0;i<6;i++){
   int s=i%2?-1:1;
   auto f=[&](int j){return m.a[3][j]+s*m.a[i/2][j];};
   planes[i]={{f(0),f(1),f(2)},f(3)};
  }
 }
 bool hit(Bounds box)const{
  for(auto k:planes){
   V m{k.n.x>0?box.hi.x:box.lo.x,k.n.y>0?box.hi.y:box.lo.y,k.n.z>0?box.hi.z:box.lo.z};
   if(dot(k.n,m)+k.d<-.0001f)return false;
  }
  return true;
 }
};
#include "plant_lod.h"
struct Mesh{
 GLuint vao=0,vbo=0,instances=0;int count=0,flags=0;
 int coarse=0;
 vector<Affine> transforms,culled,farther;
 vector<float> lodRange;
 vector<Bounds> bounds;
 void init(const Vertex* data,int n,const Affine* matrices,int k,int opts){
  flags=opts;count=n;
  glGenVertexArrays(1,&vao);glBindVertexArray(vao);
  glGenBuffers(1,&vbo);glBindBuffer(GL_ARRAY_BUFFER,vbo);
  PlantShape lod;
  if((opts&6)&&k>=2&&n>440&&lod.build(data,n,opts&2)){
   coarse=int(lod.vertices.size());
   glBufferData(GL_ARRAY_BUFFER,sizeof(Vertex)*(n+coarse),nullptr,GL_STATIC_DRAW);
   glBufferSubData(GL_ARRAY_BUFFER,0,sizeof(Vertex)*n,data);
   glBufferSubData(GL_ARRAY_BUFFER,sizeof(Vertex)*n,sizeof(Vertex)*coarse,lod.vertices.data());
   farther.reserve(k);lodRange.reserve(k);
  }else glBufferData(GL_ARRAY_BUFFER,sizeof(Vertex)*n,data,GL_STATIC_DRAW);
  glVertexAttribPointer(0,3,GL_FLOAT,GL_FALSE,20,(void*)0);
  glVertexAttribPointer(1,4,GL_BYTE,GL_TRUE,20,(void*)12);
  glVertexAttribPointer(2,4,GL_UNSIGNED_BYTE,GL_TRUE,20,(void*)16);
  glGenBuffers(1,&instances);glBindBuffer(GL_ARRAY_BUFFER,instances);
  glBufferData(GL_ARRAY_BUFFER,sizeof(Affine)*k,matrices,k>1?GL_STREAM_DRAW:GL_STATIC_DRAW);
  for(int i=0;i<3;i++){glVertexAttribPointer(i+3,4,GL_FLOAT,GL_FALSE,48,(void*)(uintptr_t)(16*i));glVertexAttribDivisor(i+3,1);}
  for(int i=0;i<6;i++)glEnableVertexAttribArray(i);
  transforms.assign(matrices,matrices+k);culled.reserve(k);
  Bounds local;
  for(int j=0;j<n;j++)local.grow(data[j].p);
  for(auto& m:transforms){
   terrain.instance(data,n,m,flags);
   Bounds b;
   for(int t=0;t<8;t++)b.grow(m*V{t&1?local.hi.x:local.lo.x,t&2?local.hi.y:local.lo.y,t&4?local.hi.z:local.lo.z});
   bounds.push_back(b);
   if(coarse)lodRange.push_back(sq((flags&2)?std::clamp((b.hi.z-b.lo.z)*11.5f,49.f,134.f):
      std::clamp((b.hi-b.lo).len()*14.f,27.f,68.f)));
  }
 }
 void draw(const Frustum& f,float detailScale=0.f,V eye={}){
  if(bounds.size()==1){
   if(!f.hit(bounds[0]))return;
   glBindVertexArray(vao);glDrawArraysInstanced(GL_TRIANGLES,0,count,1);
  }else{
   culled.clear();farther.clear();
   for(size_t j=0;j<bounds.size();j++){
    if(!f.hit(bounds[j]))continue;
    if(coarse&&detailScale>0&&((bounds[j].lo+bounds[j].hi)*.5f-eye).len2()>lodRange[j]*detailScale)
     farther.push_back(transforms[j]);
    else culled.push_back(transforms[j]);
   }
   int fullCount=int(culled.size());
   if(!farther.empty())culled.insert(culled.end(),farther.begin(),farther.end());
   if(culled.empty())return;
   glBindVertexArray(vao);glBindBuffer(GL_ARRAY_BUFFER,instances);
   glBufferData(GL_ARRAY_BUFFER,culled.size()*sizeof(Affine),culled.data(),GL_STREAM_DRAW);
   if(fullCount)glDrawArraysInstanced(GL_TRIANGLES,0,count,fullCount);
   if(!farther.empty())glDrawArraysInstancedBaseInstance(GL_TRIANGLES,count,coarse,(int)farther.size(),fullCount);
  }
 }

};
