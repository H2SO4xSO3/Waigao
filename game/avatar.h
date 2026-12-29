#pragma once
#include "motion.h"
#include "gl.h"

// Articulated character. Rest points and smooth weights come from frog_mesh.py.
// The same joint palette drives the visible skin, the sun shadow and Blender playback.
namespace avatar {
enum Part {BODY, NECK, HEAD, EYE, EYE2, ARM, ARM2, FOREARM, FOREARM2, HAND, HAND2,
           THIGH, THIGH2, SHIN, SHIN2, FOOT, FOOT2, SMILE, COUNT};
constexpr V X{1,0,0},Y{0,1,0},Z{0,0,1};
struct Frame{
 V p{},x=X,y=Y,z=Z;
 V vec(V a)const{return x*a.x+y*a.y+z*a.z;}
 V operator()(V a)const{return p+vec(a);}
};
Frame combine(Frame a,Frame b){return {a(b.p),a.vec(b.x),a.vec(b.y),a.vec(b.z)};}
Frame angles(float yaw=0,float tilt=0,float roll=0){
 V x=right(yaw),y=face(yaw)*cosf(tilt)+Z*sinf(tilt),z=cross(x,y);
 return {{},x*cosf(roll)-z*sinf(roll),y,z*cosf(roll)+x*sinf(roll)};
}
Frame about(V at,V to,Frame basis={}){
 basis.p=to-basis.vec(at);return basis;
}
V pivot[COUNT];
Mat palette[COUNT];
Frame frames[COUNT];
Frame link(int from,int to,V a,V b){
 // Shortest rotation, scaling only along the bone if a stair changes the reach.
 V ref=pivot[to]-pivot[from],u=ref.unit(),v=(b-a).unit();
 V k=cross(u,v);
 float stretch=(b-a).len()/max(ref.len(),1.e-5f)-1;
 auto rot=[&](V x){
  return x+cross(k,x)+cross(k,cross(k,x))/max(.00001f,1+dot(u,v))+v*(dot(x,u)*stretch);
 };
 return about(pivot[from],a,{{},rot(X),rot(Y),rot(Z)});
}
void joint(int j,Frame map,Frame root){
 Frame f=frames[j]=combine(root,map);
 auto& m=palette[j];
 m.row(0,{f.x.x,f.y.x,f.z.x},f.p.x);
 m.row(1,{f.x.y,f.y.y,f.z.y},f.p.y);
 m.row(2,{f.x.z,f.y.z,f.z.z},f.p.z);
 m.a[3][3]=1.f;
}
struct Batch {
 GLuint vao=0,verts=0,indices=0;
 unsigned count=0;
 void load(Reader& src){
  auto n=src.get();count=src.get();
  if(!n||n>200000||!count||count%3||count>1250000)fail("Bad actor geometry");
  auto data=src.take(28*n),idx=src.take(4*count);
  glGenVertexArrays(1,&vao);glBindVertexArray(vao);
  glGenBuffers(1,&verts);glBindBuffer(GL_ARRAY_BUFFER,verts);
  glBufferData(GL_ARRAY_BUFFER,28*n,data,GL_STATIC_DRAW);
  glGenBuffers(1,&indices);glBindBuffer(GL_ELEMENT_ARRAY_BUFFER,indices);
  glBufferData(GL_ELEMENT_ARRAY_BUFFER,4*count,idx,GL_STATIC_DRAW);
  glVertexAttribPointer(0,3,GL_FLOAT,GL_FALSE,28,(void*)0);
  glVertexAttribPointer(1,3,GL_BYTE,GL_TRUE,28,(void*)12);
  glVertexAttribPointer(2,4,GL_UNSIGNED_BYTE,GL_TRUE,28,(void*)16);
  glVertexAttribPointer(6,4,GL_UNSIGNED_BYTE,GL_FALSE,28,(void*)20);
  glVertexAttribPointer(7,4,GL_UNSIGNED_BYTE,GL_TRUE,28,(void*)24);
  for(int i:{0,1,2,6,7})glEnableVertexAttribArray(i);
  glBindVertexArray(0);
 }
 void draw()const{
  glBindVertexArray(vao);glDrawElements(GL_TRIANGLES,count,GL_UNSIGNED_INT,nullptr);
 }
} full,proxy;
void upload(const string& data){
 Reader r{(const u8*)data.data(),data.size()};
 if(r.get()!=0x3146574e||r.get()!=COUNT)fail("Unsupported character data");
 memcpy(pivot,r.take(sizeof(pivot)),sizeof(pivot));
 full.load(r);proxy.load(r);
 if(r.n)fail("Excess actor data");
 logline("Naiwa skin %d triangles, shadow %d, %d joints",full.count/3,proxy.count/3,COUNT);
}
struct FriendMesh{
 V pivots[COUNT];
 Batch detail,shadow;
} models[characterCount];
void uploadFamily(const string& data){
 Reader r{(const u8*)data.data(),data.size()};
 for(int i=1;i<characterCount;i++){
  if(r.get()!=0x314D4146||r.get()!=COUNT)fail("Bad family mesh");
  memcpy(&bodyHeight[i],r.take(4),4);
  auto& model=models[i];
  memcpy(model.pivots,r.take(sizeof(model.pivots)),sizeof(model.pivots));
  model.detail.load(r);model.shadow.load(r);
 }
 if(r.n)fail("Unrecognized family data");
}
void draw(Program& program,bool simple,int skin=0){
 static_assert(COUNT==18&&sizeof(Mat)==16*sizeof(float));
 glUniformMatrix4fv(program.loc("joints[0]"),COUNT,GL_TRUE,&palette[0].a[0][0]);
 if(!skin)(simple?proxy:full).draw();
 else (simple?models[skin].shadow:models[skin].detail).draw();
}
// Four short characters keep their neutral expression. Only locomotion moves the limbs.
void familyPose(const Player& s,int skin,bool pov){
 const V* bind=models[skin].pivots;
 float h=bodyHeight[skin],g=s.gait;
 float step=sinf(s.phase), lift=std::abs(cosf(s.phase))*g;
 Frame root=angles(pov?s.yaw:s.facing);root.p=s.p;
 if(pov)root.p.z=s.renderZ;
 float hop=skin==1?.082f:.025f;
 float sway=(skin==1?.10f:.036f)*step*g;
 V center=bind[BODY];
 Frame shape=about(center,center+V{sway*h*.16f,0,h*(hop*lift-.026f*s.air)-s.landBend},
                   angles(0,-.055f*s.running,-.046f*s.lean+sway));
 for(int i=0;i<COUNT;i++)joint(i,shape,root);
 for(int i=0;i<2;i++){
  float d=i?-1:1;
  V at=bind[FOOT+i];
  V shift{0,step*g*d*h*.092f,h*(max(0.f,cosf(s.phase)*d)*g*.107f+.03f*s.air)};
  joint(FOOT+i,about(at,at+shift,angles(0,-.18f*step*g*d)),root);
  V arm=bind[HAND+i];
  joint(HAND+i,combine(shape,about(arm,arm,angles(0,-.39f*step*g*d))),root);
  joint(EYE+i,shape,root);
 }
 if(skin==3){
  V tail=bind[NECK];
  joint(NECK,combine(shape,about(tail,tail,angles(.24f*step*g,.09f*lift))),root);
 }
}
void pose(const Player& s,int skin=0,bool firstPerson=::firstPerson){
 if(skin){familyPose(s,skin,firstPerson);return;}
 // The simulation capsule, the camera eye height and the jump arc are independent of this rig.
 const float t=s.phase,w=s.gait,run=s.running,air=s.air,l=s.lean;
 float q=s.salute;
 Frame root=angles(firstPerson?s.yaw:s.facing);
 root.p=s.p;
 if(firstPerson)root.p.z=s.renderZ;
 float turn=cosf(t-.65f)*w;
 float breath=sinf(s.clock*2.57f)*(1-w)*.0046f;
 float drop=(.069f+.032f*run)*w+.038f*air+.219f*q+s.landBend;
 float bounce=-cosf(2*t-1.32f)*w*(.018f+.018f*run);
 V waist=pivot[BODY]+V{.035f*turn,-.025f*w-.027f*run,-drop+bounce+breath};
 Frame body=about(pivot[BODY],waist,angles(-.113f*turn-.172f*q,-.031f*w-.135f*run-.052f*air-.018f*q,-.070f*l+.028f*turn));
 joint(BODY,body,root);
 Frame neck=combine(body,about(pivot[NECK],pivot[NECK],angles(.051f*turn,.068f*run+.016f*air,-.024f*turn)));
 joint(NECK,neck,root);
 float gaze=firstPerson?0:.205f*sinf(delta(s.facing,s.yaw))*(1-w);
 float nod=.016f*sinf(1.78f*s.clock)+.017f*w*sinf(2*t)+.058f*run-.083f*s.pitch+.067f*air;
 Frame head=combine(neck,about(pivot[HEAD],pivot[HEAD],angles(gaze+.031f*turn-.173f*q,nod,.012f*sinf(s.clock*1.94f)+.049f*q)));
 joint(HEAD,head,root);
 Frame smile=head;smile.p+=head.z*(.0114f*q);joint(SMILE,smile,root);
 float blink=1-.946f*ease(1-std::abs(fmodf(s.clock+1.174f,4.139f)-3.817f)/.093f);
 for(int i=0;i<2;i++){
  float side=i?1.f:-1.f;
  V eye=pivot[EYE+i];
  joint(EYE+i,combine(head,about(eye,eye,{{},X,Y,Z*blink})),root);
  // The supporting foot travels backwards at ground speed. Rolling the heel
  // through the transition gives the broad toes clearance at push-off.
  float phase=t+(i?0:Pi);
  float u=phase/Tau-floorf(phase/Tau);
  float stance=mix(.398f,.222f,run);
  float travel=stance*mix(1.45f,2.63f,run)*.5f;
  float fly=sat((u-stance)/(1-stance)),lift=max(0.f,sinf(Pi*fly));
  float stride=u<stance?1-2*u/stance:-cosf(Pi*fly);
  float backwards=u<stance?ease((u/stance-.56f)/.42f):1-ease((fly-.12f)/.57f);
  float tip=w*(.102f*max(0.f,stride)-(.24f+.47f*run)*backwards-.21f*lift);
  tip=mix(tip,i?.042f:-.54f,air);
  float toeLift= .26f*max(0.f,-sinf(tip))+.082f*max(0.f,sinf(tip));
  V ankle=pivot[FOOT+i];
  ankle.x+=side*(-.055f*w+.045f*air+.277f*q);
  ankle.y+=mix(w*(stride*travel-.016f*run),i?.185f:-.212f,air)+side*.034f*q;
  ankle.z+=toeLift+w*lift*(.074f+.073f*run)*(1-.26f*stride)+air*(i?.068f:.129f);
  if(s.grounded&&air<.16f){
   float floor=terrain.floorZ(root(ankle),s.p.z+.187f);
   if(fabsf(floor-s.p.z)<.19f)ankle.z+=(floor-s.p.z)*(1-.85f*lift*w);
  }
  V hip=body(pivot[THIGH+i]);
  V axis=ankle-hip;
  float len=axis.len(),l1=(pivot[THIGH+i]-pivot[SHIN+i]).len(),l2=(pivot[FOOT+i]-pivot[SHIN+i]).len();
  float along=max(.01f,(sq(l1)-sq(l2)+sq(len))*.5f/max(.01f,len));
  V front=V{side*(.074f+.23f*air+2.51f*q),1,0}.unit();
  V pole=(front-axis.unit()*dot(front,axis.unit())).unit();
  V knee=hip+axis.unit()*along+pole*sqrtf(max(.000006f,sq(l1)-sq(along)));
  joint(THIGH+i,link(THIGH+i,SHIN+i,hip,knee),root);
  joint(SHIN+i,link(SHIN+i,FOOT+i,knee,ankle),root);
  joint(FOOT+i,about(pivot[FOOT+i],ankle,angles(side*(.248f*q-.226f*w),tip)),root);

  // At rest both palms lie over the cream patch. Open the elbows before
  // swinging the forearms out past the widest section of the belly.
  V shoulder=pivot[ARM+i],elbow=pivot[FOREARM+i],wrist=pivot[HAND+i];
  float swing=-side*cosf(t-.23f);
  float reach=.114f+.077f*run;
  float arms=ease(w*1.8f);
  V movingE=shoulder+V{side*(.182f+.021f*run),.003f+swing*reach,-.213f+.037f*run+.024f*swing};
  V movingW=movingE+V{side*.017f,.149f+.059f*run+.043f*swing,-.171f+.10f*run+.067f*swing};
  V a=mix(elbow,movingE,arms);
  V b=mix(wrist,movingW,arms);
  b.x+=side*.073f*sinf(arms*Pi);
  a=mix(a,shoulder+V{side*.274f,.028f,-.097f},air);
  b=mix(b,shoulder+V{side*.447f,.184f,-.097f+side*.062f},air);
  if(!i){
   a=mix(a,shoulder+V{-.296f,.052f,-.065f},q);
   b=mix(b,shoulder+V{-.528f,.117f,.059f},q);
  }else{
   a=mix(a,elbow+V{.042f,-.062f,-.024f},q);
   b=mix(b,wrist+V{-.006f,-.011f,.046f},q);
  }
  Frame upper=link(ARM+i,FOREARM+i,shoulder,a);
  Frame lower=link(FOREARM+i,HAND+i,a,b);
  float handTurn=side*(arms*1.079f+air*1.765f);
  float handPitch=arms*(-.91f+.43f*run+.29f*swing)-.136f*air;
  Frame wristRot=combine(angles(0,handPitch),angles(handTurn));
  if(!i&&q>0){
   Frame raised=combine(angles(0,0,1.087f*q),angles(-2.67f*q,0,0));
   wristRot=combine(raised,wristRot);
  }
  Frame palm=about(wrist,b,wristRot);
  joint(ARM+i,combine(body,upper),root);
  joint(FOREARM+i,combine(body,lower),root);
  joint(HAND+i,combine(body,palm),root);
 }
}
}

