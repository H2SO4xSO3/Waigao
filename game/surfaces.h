#pragma once
#include "gl.h"

// Six embedded 1K layers come from the portable Blender project. A seventh
// tile gives the existing coarse hedges a fine, mipmapped layer of leaves.
struct SurfaceArray {
 GLuint tex=0;
 static constexpr int size=1024;
 void broadleaf(u8* dst){
  u32 state=73109;
  auto next=[&](){state=state*1664525u+1013904223u;return (state>>8)*(1.f/16777216.f);};
  for(int i=0;i<3310;i++){
   float x=next()*size,y=next()*size,t=next()*Tau;
   float c=cosf(t),s=sinf(t),a=9+next()*17,b=a*(.31f+next()*.37f);
   float tilt=next()-.5f,shade=.249f+.388f*next()+.15f*i/3310;
   int d=int(a)+2;
   for(int j=int(y)-d;j<=int(y)+d;j++)for(int k=int(x)-d;k<=int(x)+d;k++){
    float u=((k-x)*c+(j-y)*s)/a,v=((k-x)*s-(j-y)*c)/b;
    float edge=1.f-u*u;
    if(fabsf(v)>edge)continue;
    u8* p=dst+4*((j&(size-1))*size+(k&(size-1)));
    float ridge=v<0?-.29f:.29f,slope=tilt+u*.38f;
    p[0]=u8(255*sat(.5f+.42f*(c*slope+s*ridge)));
    p[1]=u8(255*sat(.5f+.42f*(s*slope-c*ridge)));
    p[2]=u8(255*sat(shade+.17f*edge-.12f*fabsf(v)+(fabsf(v)<.061f?.13f:0)));
    p[3]=255;
   }
  }
 }
 void init(string& raw){
  constexpr size_t layer=size*size*4;
  if(raw.size()!=layer*6)fail("Invalid material atlas");
  raw.resize(7*layer);
  broadleaf(reinterpret_cast<u8*>(raw.data()+6*layer));
  glGenTextures(1,&tex);
  glActiveTexture(GL_TEXTURE7);glBindTexture(GL_TEXTURE_2D_ARRAY,tex);
  glTexImage3D(GL_TEXTURE_2D_ARRAY,0,GL_RGBA8,size,size,7,0,GL_RGBA,GL_UNSIGNED_BYTE,raw.data());
  glGenerateMipmap(GL_TEXTURE_2D_ARRAY);
  glTexParameteri(GL_TEXTURE_2D_ARRAY,GL_TEXTURE_MIN_FILTER,GL_LINEAR_MIPMAP_LINEAR);
  glTexParameteri(GL_TEXTURE_2D_ARRAY,GL_TEXTURE_MAG_FILTER,GL_LINEAR);
  const char* exts=(const char*)glGetString(GL_EXTENSIONS);
  if(exts&&strstr(exts,"GL_EXT_texture_filter_anisotropic")){
   float maximum=1;
   glGetFloatv(0x84FF,&maximum); // MAX_TEXTURE_MAX_ANISOTROPY_EXT
   glTexParameterf(GL_TEXTURE_2D_ARRAY,0x84FE,min(maximum,4.f));
  }
  glActiveTexture(GL_TEXTURE0);
 }
};
