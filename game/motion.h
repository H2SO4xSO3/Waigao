#pragma once
#include "base.h"
// Static geometry is queried in 2 m bins. Height is never flattened into a 2D
// walk mask: an open passage can be walked both above and below its deck.
struct Triangle{
 V a,b,c,n,lo,hi;
 u32 stamp=0;
 int kind;
};
struct Terrain{
 static constexpr int W=164,H=236;
 vector<u32> grid[W*H];
 vector<Triangle> tris;
 u32 stamp=0;
 static int gx(float x){return std::clamp(int(floorf(x*.5f))+82,0,W-1);}
 static int gy(float y){return std::clamp(int(floorf(y*.5f))+40,0,H-1);}
 void add(V a,V b,V c,int kind){
  V lo=vmin(vmin(a,b),c),hi=vmax(vmax(a,b),c);
  if(lo.z>23.8f||hi.z<-.1f||lo.x>157||hi.x<-157||lo.y>381||hi.y<-74)return;
  V n=cross(b-a,c-a);if(n.len2()<1.e-15f)return;
  u32 key=tris.size();
  tris.push_back({a,b,c,n.unit(),lo,hi,0,kind});
  for(int y=gy(lo.y);y<=gy(hi.y);++y)for(int x=gx(lo.x);x<=gx(hi.x);++x)grid[y*W+x].push_back(key);
 }
 void instance(const Vertex* v,int n,Affine m,int flags){
  if(flags&4)return; // Soft hedges and flower beds
  if(flags&2){
   V p=m*V{},r=m*V{.177f,0,0}-p;
   // The broad unpainted trunks have a thicker bole. A finer circular
   // proxy keeps tangential contacts independent of the crown rotation.
   int sides=(flags&16)?16:8;
   if(flags&16)r={r.len()*(.217f/.177f),0,0};
   for(int i=0;i<sides;i++){
    V a=p+rotate(r,Tau*i/sides),b=p+rotate(r,Tau*(i+1)/sides);
    add(a,b,a+up*4,0);add(b,b+up*4,a+up*4,0);
   }
   return;
  }
  for(int i=0;i<n;i+=3)add(m*v[i].p,m*v[i+1].p,m*v[i+2].p,v[i].kind);
 }
 template<class F>void query(V a,V b,F fn){
  if(++stamp==0){for(auto& t:tris)t.stamp=0;stamp=1;}
  for(int y=gy(a.y);y<=gy(b.y);y++)for(int x=gx(a.x);x<=gx(b.x);x++){
   for(u32 id:grid[y*W+x]){
    Triangle& t=tris[id];if(t.stamp==stamp)continue;
    t.stamp=stamp;
    if(t.lo.z>b.z||t.hi.z<a.z||t.lo.x>b.x||t.hi.x<a.x||t.lo.y>b.y||t.hi.y<a.y)continue;
    fn(t);
   }
  }
 }
 // Clip wall faces to the occupied vertical interval before resolving in XY.
 static int clip(const V* poly,int n,V* out,float z,float sign){
  int count=0;
  for(int i=0;i<n;++i){
   V a=poly[i],b=poly[(i+1)%n];
   bool ax=(a.z-z)*sign>=0,bx=(b.z-z)*sign>=0;
   if(ax)out[count++]=a;
   if(ax!=bx)out[count++]=mix(a,b,(z-a.z)/(b.z-a.z));
  }
  return count;
 }
 static V nearPoint(V p,V a,V b){
  V ab=b-a;
  return a+ab*sat(dot(p-a,ab)/max(1.e-15f,ab.len2()));
 }
 static bool inXY(V p,const Triangle& t){
  float a=det(t.b-t.a,p-t.a),b=det(t.c-t.b,p-t.b),c=det(t.a-t.c,p-t.c);
  return (min(a,min(b,c))>=-1.e-6f||max(a,max(b,c))<=1.e-6f);
 }
 float floorZ(V p,float maxZ,int* kind=nullptr){
  float best=-.01f;
  const float rr=.105f;
  query({p.x-rr,p.y-rr,-.02f},{p.x+rr,p.y+rr,maxZ},[&](const Triangle& t){
   if(t.hi.z<=best||fabsf(t.n.z)<.65f)return;
   if(!inXY(p,t)){
    if(fabsf(t.n.z)<.999f||t.hi.z<.18f)return;
    auto edge=[&](V a,V b){return (nearPoint(p.xy(),a.xy(),b.xy())-p.xy()).len2()<rr*rr;};
    if(!edge(t.a,t.b)&&!edge(t.b,t.c)&&!edge(t.c,t.a))return;
   }
   float z=t.a.z-((p.x-t.a.x)*t.n.x+(p.y-t.a.y)*t.n.y)/t.n.z;
   if(z>best&&z<=maxZ){best=z;if(kind)*kind=t.kind;}
  });
  return best;
 }
 float ceiling(V p){
  float best=128;
  query({p.x-.01f,p.y-.01f,p.z+1.65f},{p.x+.01f,p.y+.01f,p.z+3.f},[&](const Triangle& t){
   if(fabsf(t.n.z)<.05f||!inXY(p,t))return;
   float z=t.a.z-((p.x-t.a.x)*t.n.x+(p.y-t.a.y)*t.n.y)/t.n.z;
   if(z>p.z+1.65f)best=min(z,best);
  });return best;
 }
 // Constrain the requested displacement at the *start* of the tick. A contact
 // can remove an inward component but can never add speed. In particular, an
 // overlap left by a changing foot height is not a positional impulse.
 V slide(V p,V request,float step,float* overlap=nullptr,float radius=.27f){
  V move=request.xy();
  const float distance=move.len(), reach=distance+radius;
  const float z0=p.z+step,z1=p.z+1.76f;
  for(int iter=0;iter<4;iter++){
   V start=move;
   auto restrictMotion=[&](V n,float gap){
    // n points out of the obstacle. Allow travel up to the contact, or
    // tangential/escaping travel only if already touching it.
    float allowed=-max(0.f,gap),along=dot(n,move);
    if(along<allowed)move+=n*(allowed-along);
   };
   query({p.x-reach,p.y-reach,z0},{p.x+reach,p.y+reach,z1},[&](const Triangle& t){
    // A deck containing our centre is a vertical support/ceiling. Its
    // internal triangulation edges must not act like horizontal walls.
    if(fabsf(t.n.z)>.65f&&inXY(p,t))return;
    V v[6]={t.a,t.b,t.c},q[6];
    int count=clip(v,3,q,z0,1);
    count=clip(q,count,v,z1,-1);if(count<2)return;
    V diff;float best=reach*reach;
    for(int i=0;i<count;i++){
     V d=p.xy()-nearPoint(p.xy(),v[i].xy(),v[(i+1)%count].xy());
     float h=d.len2();if(h<best){best=h;diff=d;}
    }
    if(best>=reach*reach)return;
    float d=sqrtf(best);
    if(overlap)*overlap=max(*overlap,radius-d);
    if(d>1.e-6f)restrictMotion(diff/d,d-radius);
   });
   restrictMotion({1,0,0},p.x+152.3f);
   restrictMotion({-1,0,0},152.3f-p.x);
   restrictMotion({0,-1,0},375.f-p.y);
   float south=-50.5f+std::clamp(.176f*(p.x+move.x),-14.65f,15.71f);
   if(p.y+move.y<south){
    V normal=V{-.176f,1,0}.unit();
    if(south<=-65.15f||p.x>=15.71f/.176f)
     restrictMotion({0,1,0},p.y-south);
    else restrictMotion(normal,(p.y+50.5f-.176f*p.x)*normal.y);
   }
   if((move-start).len2()<1e-12f)break;
  }
  if(dot(move,request)<0)return {};
  return move;
 }
 // Test sight to a nameplate against the same solid surfaces used for walking.
 // Restrict each query to a short piece of the ray, never a campus-sized box.
 bool obstructed(V a,V b){
  V v=b-a;
  int count=std::max(1,int(v.len()/3.f));
  V d=v/float(count);
  for(int i=0;i<count;i++){
   V p=a+d*float(i),q=p+d;
   bool blocked=false;
   query(vmin(p,q),vmax(p,q),[&](const Triangle& t){
    if(blocked)return;
    float denom=dot(d,t.n);
    if(fabsf(denom)<.00001f)return;
    float f=dot(t.a-p,t.n)/denom;
    if(f<0||f>1)return;
    V x=p+d*f;
    blocked=dot(cross(t.b-t.a,x-t.a),t.n)>=0&&dot(cross(t.c-t.b,x-t.b),t.n)>=0&&
            dot(cross(t.a-t.c,x-t.c),t.n)>=0;
   });
   if(blocked)return true;
  }
  return false;
 }
 // Sweep the camera from the shoulder to the desired position. The face test
 // handles broad walls, and closest-point edge tests catch poles and corners.
 float arm(V a,V dir,float len){
  V b=a+dir*len,r{.175f,.175f,.175f};
  float best=len;
  query(vmin(a,b)-r,vmax(a,b)+r,[&](const Triangle& t){
   float s=dot(a-t.a,t.n),v=dot(dir,t.n);
   if(s*v<=0&&fabsf(v)>1e-6f){
    float d=max(0.f,(fabsf(s)-.157f)/fabsf(v));
    if(d<best){
     V p=a+dir*d;
     if(dot(cross(t.b-t.a,p-t.a),t.n)>=0&&dot(cross(t.c-t.b,p-t.b),t.n)>=0&&dot(cross(t.a-t.c,p-t.c),t.n)>=0)best=d;
    }
   }
   auto edge=[&](V x,V y){
    V e=y-x,w=a-x;float l=e.len2(),k=dot(dir,e),u=dot(w,e),v=dot(w,dir);
    float h=sat((u-v*k)/max(1.e-12f,l-k*k));
    float dist=std::clamp(k*h-v,0.f,len);
    float ed=(w+dir*dist-e*h).len2();
    if(ed<.157f*.157f)best=min(best,dist-sqrtf(.157f*.157f-ed));
   };
   edge(t.a,t.b);edge(t.b,t.c);edge(t.c,t.a);
  });
  return max(.032f,best-.018f);
 }
} terrain;
constexpr const wchar_t* characterNames[]={L"奶蛙",L"奶蛋",L"小奶蛙",L"奶鼠",L"奶豆"};
constexpr int characterCount=int(std::size(characterNames));
int localSkin=0;
float bodyHeight[characterCount]={1.736f,1.28f,1.18f,1.38f,1.f};
bool firstPerson=true;
float fieldOfView=71.f;
struct Input{
 bool w=false,a=false,s=false,d=false,sprint=false,jump=false;
};
struct Player {
 V p,vel;
 float yaw=0,pitch=0,facing=0,dist=4.05f,wantDist=4.05f,boom=4.05f;
 float clock=0,phase=0,gait=0,running=0,air=0,lean=0,renderZ=0,zoomRun=0;
 float salute=0,poseTime=0,landBend=0;
 float groundZ=0,stepTime=0,grace=.075f,jumpTime=0,launchZ=0;
 bool grounded=true,footstep=false;
 int surface=0,last=0;
 void warp(int i){
  *this=Player{};last=i;
  const auto& s=spots[i];p=s.spawn;yaw=facing=s.yaw;pitch=s.pitch;
  renderZ=groundZ=p.z=terrain.floorZ(p,p.z+.32f,&surface);
 }
 void update(Input in,float dt){
  clock+=dt;
  float speed=in.sprint?6.35f:2.35f;
  V input=face(yaw)*float(in.w-in.s)+right(yaw)*float(in.d-in.a);
  V wish=input.unit();
  if(input.len2()>.1f){
   float turn=delta(facing,atan2f(wish.x,wish.y));
   facing+=std::clamp(turn*follow(16,dt),-12*dt,12*dt);
   lean=mix(lean,std::clamp(-turn,-1.f,1.f),follow(8,dt));
  }else lean*=expf(-7*dt);
  V v=mix(vel.xy(),wish*speed,follow(grounded?(input.len2()>0?13:19):4,dt));
  if(v.len2()<.00025f)v={};
  if(in.jump)jumpTime=.11f;
  if(grounded)grace=.075f;else grace=max(0.f,grace-dt);
  if(jumpTime>0&&grace>0&&terrain.ceiling(p)-p.z>1.805f){
   launchZ=p.z;vel.z=5.77f;grounded=false;jumpTime=0;grace=0;
  }
  jumpTime-=dt;
  float step=grounded?.345f:.035f;
  // Preserve the clearance already allowed on the takeoff step until
  // the feet rise past it. Landing still uses the narrow airborne probe.
  float sideStep=vel.z>0?max(step,launchZ+.345f-p.z):step;
  V actual{};
  if(v.len2()>0&&dt>0){
   V move=terrain.slide(p,v*dt,sideStep);
   p+=move;actual=move/dt;
  }
  vel.x=actual.x;vel.y=actual.y;
  vel.z-=16.5f*dt;
  if(vel.z>0){
   float clearance=terrain.ceiling(p)-1.787f;
   if(clearance<p.z+vel.z*dt)vel.z=0;
  }
  groundZ=terrain.floorZ(p,p.z+step,&surface);
  p.z+=vel.z*dt;
  bool land=vel.z<=0&&(p.z<=groundZ+.002f||(grounded&&p.z-groundZ<=.335f));
  landBend*=expf(-15.f*dt);
  if(land&&!grounded&&vel.z<-2)landBend=min(.071f,-vel.z*.0113f);
  if(land){if(!grounded&&vel.z<-2)footstep=true;p.z=groundZ;vel.z=0;}
  grounded=land;
  float fSpeed=actual.len();
  poseTime=max(0.f,poseTime-dt);
  if(fSpeed>.095f||!grounded)poseTime=0.f;
  salute=mix(salute,poseTime>0?1.f:0.f,follow(poseTime>0?8.f:13.f,dt));
  running=mix(running,sat((fSpeed-2.4f)/3.85f),follow(10,dt));
  gait=mix(gait,grounded?sat(fSpeed*.69f):0.f,follow(14,dt));
  air=mix(air,grounded?0.f:1.f,follow(16,dt));
  stepTime+=dt;
  if(grounded){
   float stride=mix(1.45f,2.63f,running);
   float prev=phase;
   phase+=min(2.46f,fSpeed/stride)*Tau*dt;
   if(int((prev+.15f)/Pi)!=int((phase+.15f)/Pi)&&stepTime>.18f&&fSpeed>.45f){stepTime=0;footstep=true;}
   if(phase>=Tau)phase-=Tau;
  }
  renderZ=mix(renderZ,p.z,follow(grounded?26:48,dt));
  dist=mix(dist,wantDist,follow(10,dt));
  zoomRun=mix(zoomRun,running,follow(4.5f,dt));
 }
 // A free camera has no physical character. A first-person or wall-faded
 // character can be invisible to the camera but still present in the world.
 struct View{V eye,f,r;float yscale,alpha;bool hasActor=true;};
 View camera(float dt,bool snap=false){
  V f=face(yaw)*cosf(pitch)-up*sinf(pitch),r=right(yaw);
  float relative=bodyHeight[localSkin]/bodyHeight[0];
  V origin=p.xy()+up*(renderZ+(.910f+.325f*ease((dist-2.63f)/1.39f))*relative);
  if(firstPerson){
   float sway=.009f*gait*(1-.42f*running);
   V eye=p.xy()+up*(renderZ+1.663f*relative-sway*cosf(phase*2))+r*(sway*sinf(phase));
   eye.z=std::min(eye.z,terrain.ceiling(p)-.108f);
   return {eye,f,r,1.f/tanf((fieldOfView+zoomRun*1.65f)*Pi/360),0};
  }
  float range=dist+.28f*zoomRun;
  V wish=-f*range+r*(.017f+.161f*ease((dist-2.63f)/1.39f));
  float limit=terrain.arm(origin,wish.unit(),wish.len());
  boom=snap?limit:min(limit,mix(boom,limit,follow(8,dt)));
  V eye=origin+wish.unit()*boom;
  float fade=ease((boom-.66f)/.97f);
  return {eye,f,r,1.f/tanf((52+zoomRun*3.0f)*Pi/360),fade};
 }
} player;
