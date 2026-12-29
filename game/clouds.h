#pragma once
#include "daylight.h"

// The full hemisphere is independent of camera rotation. Cache two neighbouring
// light integrations, refreshing the second a strip at a time as the clock runs.
// Each stores premultiplied in-scattered radiance and remaining transmittance.
struct CloudField{
 Program trace;
 Target dome[2],scrub,cast,shade;
 GLuint volume=0;
 int current=0,rows=0;
 int activeTier=-1;
 double epoch=-1.,shadowAt=-1.,previewAt=-1.;
 V timing{};
 unsigned traces=0,strips=0,shadows=0,lastSeek=0;
 static constexpr int voxels=128;
 static constexpr double interval=1.;
 void init(const string& quad,GLuint empty){
  Program bake;bake.build(quad,shaders.at("cloud_noise.frag"));
  trace.build(quad,shaders.at("cloud.frag"));
  glActiveTexture(GL_TEXTURE0+11);
  glGenTextures(1,&volume);glBindTexture(GL_TEXTURE_3D,volume);
  glTexImage3D(GL_TEXTURE_3D,0,GL_RGBA8,voxels,voxels,voxels,0,GL_RGBA,GL_UNSIGNED_BYTE,nullptr);
  for(GLenum axis:{GL_TEXTURE_WRAP_S,GL_TEXTURE_WRAP_T,GL_TEXTURE_WRAP_R})
   glTexParameteri(GL_TEXTURE_3D,axis,GL_REPEAT);
  glTexParameteri(GL_TEXTURE_3D,GL_TEXTURE_MIN_FILTER,GL_LINEAR);
  glTexParameteri(GL_TEXTURE_3D,GL_TEXTURE_MAG_FILTER,GL_LINEAR);
  GLuint fb;glGenFramebuffers(1,&fb);glBindFramebuffer(GL_FRAMEBUFFER,fb);
  glDisable(GL_DEPTH_TEST);glDisable(GL_BLEND);
  glViewport(0,0,voxels,voxels);
  glBindVertexArray(empty);bake.use();
  for(int z=0;z<voxels;z++){
   glFramebufferTextureLayer(GL_FRAMEBUFFER,GL_COLOR_ATTACHMENT0,volume,0,z);
   if(z==0)complete();
   bake.set("sliceZ",(z+.5f)/voxels);
   glDrawArrays(GL_TRIANGLES,0,3);
  }
  glBindFramebuffer(GL_FRAMEBUFFER,0);glDeleteFramebuffers(1,&fb);
  glDeleteProgram(bake.id);
  glActiveTexture(GL_TEXTURE0);
  cast.init(112,112,1,false,GL_R16F,true);
  shade.init(112,112,1,false,GL_R16F,true);
  scrub.init(704,704,1,false,GL_RGBA16F,true);
  glBindFramebuffer(GL_FRAMEBUFFER,0);glUseProgram(0);glBindVertexArray(0);
  logline("Cloud noise volume %d cubed",voxels);
 }
 void render(Target& target,double minute,int tier,bool shadow,int first,int last){
  CampusClock frame;frame.minute=std::fmod(minute,1440.);
  Daylight light(frame);
  target.use();trace.use();light.set(trace);
  trace.set("field",11);trace.set("castMap",10);
  trace.set("minute",float(frame.minute));
  trace.set("tier",tier);trace.set("ground",int(shadow));
  glEnable(GL_SCISSOR_TEST);glScissor(0,first,target.w,last-first);
  glDrawArrays(GL_TRIANGLES,0,3);glDisable(GL_SCISSOR_TEST);
  if(shadow)++shadows;
  else if(first==0&&last==target.h)++traces;
  else ++strips;
 }
 void update(GLuint empty,bool preview){
  double t=campusTime.minute;
  glActiveTexture(GL_TEXTURE0);glDisable(GL_DEPTH_TEST);
  glBindVertexArray(empty);
  if(activeTier!=int(quality)){
   activeTier=int(quality);epoch=-1.;rows=0;current=0;
   int n=quality==Quality::High?2048:quality==Quality::Fast?896:1472;
   for(auto& d:dome)d.init(n,n,1,false,GL_RGBA16F,true);
   logline("Volumetric cloud resolution %d x %d",n,n);
  }
  if(shadowAt!=t){
   render(cast,t,1,true,0,cast.h);
   shade.use();bind(10,cast.col);
   trace.set("ground",2);glDrawArrays(GL_TRIANGLES,0,3);
   shadowAt=t;
  }
  if(preview){
   if(previewAt!=t){render(scrub,t,0,false,0,scrub.h);previewAt=t;}
   timing={};bind(8,scrub.col);bind(9,scrub.col);
  }else{
   int n=dome[0].h;
   double dt=std::remainder(t-epoch,1440.);
   bool seek=lastSeek!=campusTime.seeks;
   lastSeek=campusTime.seeks;
   // A seek or teleport in time cannot retain an image from another hour.
   if(seek||epoch<0||dt<0.||dt>=2.*interval||(dt>=interval&&rows<n)){
    epoch=t;current=0;dt=0;rows=0;
    render(dome[current],epoch,activeTier,false,0,n);
   }else if(dt>=interval){
    epoch=std::fmod(epoch+interval,1440.);
    dt-=interval;current^=1;rows=0;
   }
   // Finish the next key before blending. A frozen clock never advances a job.
   int required=min(n,8*int(std::ceil(dt*n/(.46*interval*8))));
   if(required>rows){
    render(dome[current^1],epoch+interval,activeTier,false,rows,required);
    rows=required;
   }
   timing={float(dt),float(dt-interval),ease(float((dt/interval-.46)/.54))};
   bind(8,dome[current].col);bind(9,rows==n?dome[current^1].col:dome[current].col);
  }
  bind(10,shade.col);glActiveTexture(GL_TEXTURE0);
  glBindVertexArray(0);
 }
 void set(Program& program)const{
  program.set("skyA",8);program.set("skyB",9);
  program.set("cloudShade",10);program.set("cloudKeys",timing);
 }
};
