#pragma once
#include "motion.h"
#include "gl.h"
#include "avatar.h"
#include "online.h"
struct Scene{
 Program stage,figure,sky,shadow,actorDepth,post,chart;
 Target wide,close,actor,map,screen;
 GLuint noise=0,empty=0;
 Target portraits[characterCount];
 Mat large,detail,body;
 Player::View camera{};
 struct Head{int id;float x,y,depth;};
 vector<Head> heads;
 float actorSpan=4.75f;
 // When players use the same destination, the camera can be inside a friend's
 // head even though their feet are over a metre away. Fade against the body axis.
 float guestOpacity(V origin,int skin,V eye)const{
  V axis=origin+up*std::clamp(eye.z-origin.z,0.f,bodyHeight[skin]);
  return ease(((eye-axis).len()-.49f)/.47f);
 }
 void projectName(int id,int skin,V p,const Player::View& cam,float xs){
  if(id!=online::room.me&&guestOpacity(p,skin,cam.eye)<.18f)return;
  V tip=p+up*bodyHeight[skin];
  V d=tip-cam.eye;
  float depth=dot(d,cam.f);
  if(depth<.42f||depth>56.f)return;
  float x=.5f+.5f*dot(d,cam.r)*xs/depth;
  float y=.5f-.5f*dot(d,cross(cam.r,cam.f))*cam.yscale/depth;
  if(x<0||x>1||y<0||y>1||terrain.obstructed(cam.eye,tip-up*.11f))return;
  heads.push_back({id,x,y,depth});
 }
 void drawGuests(Program& program,const Frustum& frustum,bool depthOnly){
  if(!online::room.live())return;
  for(const auto& m:online::room.people){
   if(!m.visible||m.id==online::room.me)continue;
   auto& p=m.pose;
   Bounds b{p.p-V{1,1,.20f},p.p+V{1,1,2.1f}};
   if(!frustum.hit(b))continue;
   float ds=(p.p-camera.eye).len2();
   if(!depthOnly){
    float fade=guestOpacity(p.p,m.skin,camera.eye);
    if(fade<=.001f)continue;
    program.set("firstView",0);program.set("opacity",fade);
    program.set("actorScale",bodyHeight[m.skin]/bodyHeight[0]);
   }
   avatar::pose(p,m.skin,false);
   avatar::draw(program,depthOnly||ds>sq(52.f),m.skin);
  }
 }
 V sun=V{.51f,-.59f,.73f}.unit(),cell{-9999,-9999,-9999};
 vector<Mesh> meshes;
 int samples=4;
 bool reduced=false;
 int maxMS=1,bufferSamples=-1;
 struct DrawJob {float key;Mesh* item;};
 vector<DrawJob> order;
 void setQuality(Quality q){
  quality=q;
  samples=min(maxMS,q==Quality::Fast?1:q==Quality::Standard?2:4);
  logline("quality %d MSAA %d",int(q),samples);
 }
 void init(){
  auto bytes=getAssets();
  auto vs=shaders.at("world.vert"),fs=shaders.at("world.frag");
  string quad=R"(#version 430
out vec2 screen;
uniform float depthAt;
void main(){
 vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
 screen=p;
 gl_Position=vec4(p,depthAt,1);
})";
  stage.build(vs,fs);
  auto actorVertex=string("#version 430\n#define ACTOR\n")+vs.substr(vs.find('\n'));
  actorDepth.build(actorVertex,"#version 430\nvoid main(){}");
  figure.build(actorVertex,string("#version 430\n#define FIGURE\n")+fs.substr(fs.find('\n')));
  sky.build(quad,string("#version 430\n#define SKY\n")+fs.substr(fs.find('\n')));
  shadow.build(vs,"#version 430\nvoid main(){}");
  post.build(quad,shaders.at("post.frag"));chart.build(vs,shaders.at("map.frag"));
  glGenVertexArrays(1,&empty);
  Reader r{bytes.data(),bytes.size()};
  if(r.get()!=0x57474331)fail("Unknown mesh version");
  u32 count=r.get();meshes.resize(count);
  terrain.tris.reserve(1470000);
  size_t total=0;
  for(auto& m:meshes){
   u32 n=r.get(),k=r.get(),flags=r.get();
   auto v=(const Vertex*)r.take(n*sizeof(Vertex));auto a=(const Affine*)r.take(k*sizeof(Affine));
   m.init(v,n,a,k,flags);
   total+=n*k/3;
  }
  if(r.n)fail("Data length mismatch");
  avatar::upload(shaders.at("naiwa.mesh"));shaders.erase("naiwa.mesh");
  avatar::uploadFamily(shaders.at("family.mesh"));shaders.erase("family.mesh");
  logline("Game geometry: %u meshes, %zu triangles, %zu collision faces",count,total,terrain.tris.size());
  Bytes pixels(65536);u32 x=985;
  for(auto& v:pixels){x=x*1664525u+1013904223u;v=x>>24;}
  noise=texture(256,256,GL_R8,GL_RED,pixels.data());
  glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_WRAP_S,GL_REPEAT);glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_WRAP_T,GL_REPEAT);
  GLint maxSamples;glGetIntegerv(GL_MAX_SAMPLES,&maxSamples);
  string gpu=(char*)glGetString(GL_RENDERER);
  reduced=gpu.find("Intel")!=string::npos;
  maxMS=maxSamples;
  setQuality(reduced?Quality::Fast:Quality::Standard);
  order.reserve(meshes.size());
  wide.init(reduced?4096:8192,reduced?4096:8192,1,true);
  close.init(reduced?2048:3072,reduced?2048:3072,1,true);
  actor.init(1024,1024,1,true);
  large=lightSpace({0,152,8},541,535);
  depthPass(wide,large,false);
  map.init(2048,2048);
  map.use();glClearColor(.305,.423,.435,1);glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT);
  Mat top;top.row(0,{1.f/256,0,0},0);top.row(1,{0,1.f/256,0},-165.f/256);top.row(2,{0,0,-1.f/128},0);top.a[3][3]=1;
  chart.use();chart.set("mvp",top);chart.set("light",large);chart.set("depth",1);bind(1,wide.z);
  Frustum all(top);
  for(auto& m:meshes){chart.set("foliage",float((m.flags&6)!=0));m.draw(all);}
  glBindFramebuffer(GL_FRAMEBUFFER,0);
  bind(0,map.col);glGenerateMipmap(GL_TEXTURE_2D);glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MIN_FILTER,GL_LINEAR_MIPMAP_LINEAR);
  glBindVertexArray(0);glUseProgram(0);
  makePortraits(actorVertex);
  logline("GL init status: %u",glGetError());
 }
 // The selection row and chat use the same meshes as the live scene.
 void makePortraits(const string& vs){
  Program mug;
  mug.build(vs,R"(#version 430
 in vec3 vNormal;
 in vec4 vColor;
 out vec4 FragColor;
 void main(){
  float k=.85+.23*max(0.,dot(normalize(vNormal),normalize(vec3(-.47,-.74,.68))));
  FragColor=vec4(vColor.rgb*k,1.);
 })");
  Player dummy;dummy.facing=Pi;dummy.p.z=0;
  glEnable(GL_DEPTH_TEST);glDepthFunc(GL_LESS);glClearDepth(1);
  glActiveTexture(GL_TEXTURE0);glDisable(GL_BLEND);
  mug.use();
  for(int i=0;i<characterCount;i++){
   auto& target=portraits[i];
   target.init(192,192,min(4,maxMS));target.use();
   glClearColor(0,0,0,0);glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT);
   float heights[]={.806f,.655f,.666f,.680f,.554f},span[]={.475f,.967f,.797f,.820f,1.10f};
   float h=bodyHeight[i];
   Mat m;m.row(0,{2/(h*span[i]),0,0},0);m.row(1,{0,0,2/(h*span[i])},-heights[i]*2/span[i]);
   m.row(2,{0,.6f,0},0);m.a[3][3]=1;
   mug.set("mvp",m);mug.set("firstView",0);mug.set("actorScale",h/bodyHeight[0]);
   avatar::pose(dummy,i,false);avatar::draw(mug,false,i);
   target.resolve();glBindFramebuffer(GL_FRAMEBUFFER,0);
   bind(0,target.col);glGenerateMipmap(GL_TEXTURE_2D);
   glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MIN_FILTER,GL_LINEAR_MIPMAP_LINEAR);
  }
  glBindVertexArray(0);glBindTexture(GL_TEXTURE_2D,0);glUseProgram(0);
 }
 Mat lightSpace(V center,float span,float extent){
  Mat ortho;ortho.a[0][0]=ortho.a[1][1]=2.f/span;ortho.a[2][2]=-1.f/extent;ortho.a[3][3]=1;
  return ortho*view(center,-sun,cross(-sun,up).unit());
 }
 void depthPass(Target& target,const Mat& m,bool actorPass){
  target.use();glEnable(GL_DEPTH_TEST);glDepthFunc(GL_LESS);glClearDepth(1);glClear(GL_DEPTH_BUFFER_BIT);
  auto& program=actorPass?actorDepth:shadow;
  program.use();program.set("mvp",m);program.set("clockTime",player.clock);
  if(actorPass){
   avatar::draw(program,firstPerson&&quality!=Quality::High,localSkin);
   drawGuests(program,Frustum(m),true);
  }
  else{Frustum f(m);for(auto& ob:meshes)if(!(ob.flags&1))ob.draw(f);}
 }
 void draw(int w,int h,Player::View cam,float shiftX=0,float shiftY=0){
  camera=cam;heads.clear();
  glActiveTexture(GL_TEXTURE0);
  int sw=w,sh=h;
  if(quality==Quality::Fast&&w>1280&&h>720){
   float k=std::clamp(1080.f/h,.69f,.87f);
   sw=int(w*k+.5f);sh=int(h*k+.5f);
  }
  if(sw!=screen.w||sh!=screen.h||bufferSamples!=samples){
   screen.init(sw,sh,samples);bufferSamples=samples;
  }
  glDisable(GL_BLEND);glDisable(GL_TEXTURE_2D);
  V p=player.p;
  V center{floorf((p.x+5)/10)*10,floorf((p.y+5)/10)*10,8};
  // Retain the cached shadow tile across a narrow boundary band.
  if(fabsf(cell.x-p.x)>7.f||fabsf(cell.y-p.y)>7.f){
   cell=center;detail=lightSpace(cell,74,380);
   depthPass(close,detail,false);
  }
  avatar::pose(player,localSkin);
  bool party=online::room.live()&&online::room.count()>1;
  actorSpan=party?32.f:4.75f;
  int shadowSize=party&&!reduced?2048:1024;
  if(actor.w!=shadowSize)actor.init(shadowSize,shadowSize,1,true);
  body=lightSpace(p+up*.83f,actorSpan,party?56.f:6.f);
  depthPass(actor,body,true);
  screen.use();glDisable(GL_DEPTH_TEST);
  bool reverse=glClipControl!=nullptr;
  if(reverse){glClipControl(GL_LOWER_LEFT,GL_ZERO_TO_ONE);glDepthFunc(GL_GREATER);glClearDepth(0);}
  glClear(GL_DEPTH_BUFFER_BIT);
  float ys=cam.yscale,xs=ys*h/w,zNear=.065f,zFar=3500;
  Mat proj;
  proj.a[0][0]=xs;proj.a[1][1]=ys;proj.a[3][2]=-1;
  if(reverse)proj.a[2][3]=zNear;
  else{proj.a[2][2]=-(zFar+zNear)/(zFar-zNear);proj.a[2][3]=-2*zFar*zNear/(zFar-zNear);}
  proj.a[0][2]=-shiftX;proj.a[1][2]=-shiftY;
  Mat m=proj*view(cam.eye,cam.f,cam.r);
  if(online::room.live()){
   if(!firstPerson&&cam.alpha>.3f)projectName(online::room.me,localSkin,p,cam,xs);
   for(const auto& member:online::room.people)
    if(member.visible&&member.id!=online::room.me)
     projectName(member.id,member.skin,member.pose.p,cam,xs);
  }
  bind(1,wide.z);bind(2,close.z);bind(3,noise);bind(4,actor.z);
  glEnable(GL_DEPTH_TEST);
  auto surface=[&](Program& material){
  material.use();material.set("sun",sun);material.set("noiseTex",3);material.set("avatarDepth",4);material.set("avatarLight",body);
  material.set("light",large);material.set("closer",detail);material.set("depth",1);material.set("detail",2);
  material.set("mvp",m);material.set("clockTime",player.clock);material.set("eye",cam.eye);material.set("feet",p);
  material.set("opacity",cam.alpha);material.set("actorSpan",actorSpan);
   material.set("quality",int(quality));
  };
  surface(stage);
  Frustum f(m);
  // Feed nearby opaque architecture to depth testing before the large tree batches.
  order.clear();
  for(auto& ob:meshes)if(!(ob.flags&1)&&ob.bounds.size()==1&&f.hit(ob.bounds.front())){
   const auto& b=ob.bounds.front();
   float d=(vmin(b.hi,vmax(cam.eye,b.lo))-cam.eye).len2();
   order.push_back({d,&ob});
  }
  std::sort(order.begin(),order.end(),[](const DrawJob& a,const DrawJob& b){return a.key<b.key;});
  for(auto job:order){auto& ob=*job.item;glBindVertexArray(ob.vao);glDrawArraysInstanced(GL_TRIANGLES,0,ob.count,1);}
  float lod2=quality==Quality::High?0.f:sq(std::clamp(ys/1.408f,.67f,1.85f)*(quality==Quality::Fast?.72f:1.f));
  for(auto& ob:meshes)if(!(ob.flags&1)&&ob.bounds.size()>1)ob.draw(f,lod2,cam.eye);
  if(online::room.live()){
   surface(figure);
   drawGuests(figure,f,false);
   avatar::pose(player,localSkin);
  }
  bool lookDown=firstPerson&&player.pitch>.19f;
  if(cam.alpha>.001f||lookDown){
   surface(figure);
   figure.set("firstView",int(firstPerson));
   figure.set("viewAxis",face(player.yaw));
   if(firstPerson)figure.set("opacity",1.f);
   figure.set("actorScale",bodyHeight[localSkin]/bodyHeight[0]);
   avatar::draw(figure,false,localSkin);
  }
  // Reject sky pixels hidden by architecture and foliage before computing clouds.
  glDepthFunc(reverse?GL_GEQUAL:GL_LEQUAL);glDepthMask(GL_FALSE);
  sky.use();sky.set("depthAt",reverse?0.f:1.f);sky.set("sun",sun);sky.set("noiseTex",3);sky.set("clockTime",player.clock);
  V columns[]={cam.r/xs,cross(cam.r,cam.f)/ys,cam.f};
  columns[2]=cam.f-columns[0]*shiftX-columns[1]*shiftY;
  glUniformMatrix3fv(sky.loc("ray"),1,GL_FALSE,(float*)columns);
  glBindVertexArray(empty);glDrawArrays(GL_TRIANGLES,0,3);
  glDepthMask(GL_TRUE);glDepthFunc(reverse?GL_GREATER:GL_LESS);stage.use();
  glEnable(GL_BLEND);glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA);
  for(auto& ob:meshes)if(ob.flags&1)ob.draw(f);
  glDisable(GL_BLEND);glDisable(GL_DEPTH_TEST);
  if(reverse)glClipControl(GL_LOWER_LEFT,GL_NEGATIVE_ONE_TO_ONE);
  screen.resolve();glBindFramebuffer(GL_FRAMEBUFFER,0);
  glViewport(0,0,w,h);post.use();post.set("src",0);post.set("zbuf",1);
  post.set("samplesAO",quality==Quality::Fast?4:quality==Quality::Standard?8:18);
  post.set("nearZ",zNear);post.set("focal",xs*.5f);post.set("reverseZ",reverse?1.f:0.f);
  bind(1,screen.z);bind(0,screen.col);glBindVertexArray(empty);glDrawArrays(GL_TRIANGLES,0,3);
  glBindVertexArray(0);glUseProgram(0);
 }
} scene;
