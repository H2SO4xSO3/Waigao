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

// Indirect sky visibility below the mature roadside trees. Bake the ground
// footprint once from the placed instances, separately from the moving sun
// and electric lights. A broad crown term and a narrow contact term share
// one R8 map. The outermost texels stay white for clamp-to-edge sampling.
struct CanopyShade {
 GLuint tex=0;
 V domain{};
 int count=0;
 void init(const vector<Mesh>& meshes){
  constexpr int w=512,h=1024;
  vector<V> stems;
  Bounds box;
  for(const auto& m:meshes)if(m.flags&16){
   for(size_t i=0;i<m.transforms.size();++i){
    V p=m.transforms[i]*V{};
    float radius=.68f*(m.bounds[i].hi.z-p.z);
    stems.push_back({p.x,p.y,radius});
    box.grow(p-V{radius,radius,0});box.grow(p+V{radius,radius,0});
   }
  }
  count=int(stems.size());
  Bytes pixels(w*h,255);
  if(count){
   float span=max(box.hi.x-box.lo.x,(box.hi.y-box.lo.y)*.5f)+2;
   V center=(box.hi+box.lo)*.5f;
   domain={center.x-.5f*span,center.y-span,1.f/span};
   float step=span/w;
   for(V p:stems){
    float x=(p.x-domain.x)/step-.5f,y=(p.y-domain.y)/step-.5f;
    float r=p.z/step;
    for(int j=max(0,int(y-r));j<=min(h-1,int(y+r));++j){
     for(int i=max(0,int(x-r));i<=min(w-1,int(x+r));++i){
      float d2=sq(x-i)+sq(y-j);
      float crown=ease(1.f-d2/(r*r));
      float contact=ease(1.f-d2*sq(step)/1.61f);
      float sky=(1.f-.312f*crown)*(1.f-.403f*sq(contact));
      auto& a=pixels[j*w+i];
      a=u8(max(54.f,roundf(a*sky)));
     }
    }
   }
  }
  tex=texture(w,h,GL_R8,GL_RED,pixels.data());
  logline("West canopy visibility: %d crowns, %dx%d ground map",count,w,h);
 }
};
