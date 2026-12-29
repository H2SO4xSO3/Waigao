#pragma once
// Check continuous traversals on the actual baked mesh with player input.
// Position is assigned only at the start, never between intermediate targets.
struct WalkProbe {
 Player rider;
 float maxStep=0.f,peakSpeed=0.f;
 int airborne=0,ticks=0;
 bool ok=true;
 explicit WalkProbe(V start){
  rider.p=start;
  rider.p.z=rider.renderZ=rider.groundZ=terrain.floorZ(start,start.z+.315f);
 }
 void tick(Input in){
  V before=rider.p;
  rider.update(in,1.f/120);
  V d=rider.p-before;
  maxStep=max(maxStep,fabsf(d.z));
  peakSpeed=max(peakSpeed,d.xy().len()*120);
  airborne+=!rider.grounded;
  ticks++;
  if(peakSpeed>6.365f||maxStep>.349f)ok=false;
 }
 void go(float x,float y,bool brake=false,bool sprint=true){
  if(!ok)return;
  V aim{x,y};
  int budget=int((aim-rider.p.xy()).len()*60)+155;
  while(budget-->0){
   V rem=aim-rider.p.xy();
   if(rem.len()<(brake?.083f:.15f)){
    if(brake)for(int j=0;j<30;j++)tick({});
    return;
   }
   rider.yaw=atan2f(rem.x,rem.y);
   tick({true,false,false,false,sprint&&(!brake||rem.len()>.93f)});
  }
  ok=false;
  logline("stalled before %.2f %.2f at (%.3f,%.3f,%.3f)",x,y,rider.p.x,rider.p.y,rider.p.z);
 }
 bool at(float h,float eps=.021f){return ok&&fabsf(rider.p.z-h)<eps;}
 void report(const char* name){
  logline("%s (%.2f,%.2f,%.3f) in %.3fs, max step %.4f, speed %.4f, free ticks %d",
   name,rider.p.x,rider.p.y,rider.p.z,ticks/120.f,maxStep,peakSpeed,airborne);
 }
};
void checkNewWalks(){
 constexpr float center=-75.99f;
 for(int k:{1,-1}){
  for(float v:{-1.07f,0.f,1.07f}){
   const float a=41*Pi/180, R=18.9f+v;
   auto arc=[&](float t)->V{
    return {k*(8.44f+R*sinf(a*t)),68.777f-18.9f+R*cosf(a*t),1.127f-1.114f*t};
   };
   V high=arc(0)-V{k*1.34f,0};
   V low=arc(1)+V{k*1.54f*cosf(a),-1.54f*sinf(a)};
   bool continuous=true;
   for(int j=1;j<=35;j++){
    V pos=arc(j/36.f);
    continuous&=fabsf(terrain.floorZ(pos,pos.z+.29f)-pos.z)<.024f;
   }
   check(continuous,"curved ramp geometry follows full arc at lane center or edge");
   for(bool up:{false,true}){
    WalkProbe p(up?low:high);
    for(int j=0;j<=16;j++){
     V pt=arc((up?16-j:j)/16.f);
     p.go(pt.x,pt.y);
    }
    V target=up?high:low;
    p.go(target.x,target.y,true);
    p.report(up?"arc uphill":"arc downhill");
    check(p.at(target.z,.055f)&&p.airborne==0&&p.maxStep<.054f,
          k>0?(up?"up east arc":"down east arc"):(up?"up west arc":"down west arc"));
   }
  }
  for(float s:{-1.f,1.f}){
   bool curb=true;
   for(int j=1;j<36;j++){
    const float t=j/36.f, a=41*Pi/180*t,R=18.9f+s*1.885f;
    V spot{k*(8.44f+R*sinf(a)),68.777f-18.9f+R*cosf(a),1.127f-1.114f*t};
    curb&=fabsf(terrain.floorZ(spot,spot.z+.31f)-spot.z-.134f)<.024f;
   }
   check(curb,"one tread above each curved ramp edge");
  }
 }
 for(int j=0;j<3;j++){
  float h=.30f+j*3.92f;
  WalkProbe p({center,65.45f,h});
  p.go(center,120.48f,true);
  p.report("west classroom to north");
  check(p.at(h)&&p.airborne==0,"west passage, school, new bridge and far doorway");
  p.go(center,65.45f,true);
  check(p.at(h)&&p.airborne==0,"return through west passage on same level");
  if(j>0)for(int k:{-1,1}){
   WalkProbe edge({center,110.25f,h});
   edge.rider.yaw=k*Pi*.5f;
   for(int i=0;i<120;i++)edge.tick({true,false,false,false,true});
   float dx=k*(edge.rider.p.x-center);
   check(dx>1.2f&&dx<2.1f&&edge.at(h),"new elevated walkway railing stops sprint");
  }
 }
 WalkProbe cross({-68.f,110.25f,.015f});
 cross.go(-84.f,110.25f,true);
 cross.report("east to west beneath gallery");
 check(cross.at(0,.09f),"open ground-level cross passage under west gallery");
 WalkProbe stair({center,119.71f,.3f});
 constexpr float left=center-1.18f,right=center+1.18f,front=120.25f,back=126.35f;
 for(int i=0;i<2;i++){
  stair.go(left,front,true);
  stair.go(left,back,true);
  stair.report("stairs up half");
  check(stair.at(2.26f+3.92f*i),"first flight uphill, half landing");
  stair.go(right,back,true);
  stair.go(right,front,true);
  stair.report("stairs up");
  check(stair.at(4.22f+3.92f*i),"second flight uphill, full landing");
 }
 for(int i=1;i>=0;i--){
  stair.go(right,front,true);
  stair.go(right,back,true);
  stair.report("stairs down half");
  check(stair.at(2.26f+3.92f*i),"first flight downhill, half landing");
  stair.go(left,back,true);
  stair.go(left,front,true);
  stair.report("stairs down");
  check(stair.at(.30f+3.92f*i),"second flight downhill, full landing");
 }
 stair.go(center,119.52f,true);stair.go(center,109.4f,true);
 check(stair.at(.30f)&&stair.maxStep<.19f&&stair.airborne==0,"48 treads up, 48 down then return outside");
}


void checkFootpaths(){
 struct Garden{float nearX,farX,mid;int type;};
 const Garden beds[]={{-82.35f,-115.09212f,74.3725f,0},{81.35f,114.09212f,35.8725f,0},
                     {-73.62f,-100.74125f,.3725f,1},{-78.12f,-113.44f,37.3725f,2}};
 for(auto g:beds){
  float sign=g.farX>g.nearX?1:-1;
  auto pos=[&](int i){
   float t=i/44.f,h=max(0.f,sinf(t*Pi)),m=ease(t);
   float a=g.type==0?1.079f-.57f*h*h+.992f*m+.771f*sinf(t*6*Pi)*powf(h,.53f):
      (.53f*sinf(5*Pi*t)-.348f*sinf(2*Pi*t))*powf(h,.4f)+(g.type==1?2.131f:0.f)*m;
   return V{mix(g.nearX,g.farX,t),g.mid+a,.062f};
  };
  V start=pos(0)-V{sign*1.46f,0};start.z=.30f;
  V end=pos(44)+V{sign*.936f,0};end.z=g.type==2?0:.30f;
  WalkProbe p(start);bool onPath=true;
  for(int dir:{1,-1}){
   for(int j=0;j<=44;j++){
    V q=pos(dir==1?j:44-j);
    p.go(q.x,q.y);
    if(j>=2&&j<=42)onPath&=p.rider.p.z>.057f&&p.rider.p.z<.102f;
   }
   V target=dir==1?end:start;
   p.go(target.x,target.y,true);
   p.report("court crossing");
   check(p.at(target.z,.024f)&&onPath&&p.maxStep<.176f&&p.airborne==0,
         "sprint along the curved path, through the paved circle and under the gallery");
  }
 }
 auto lane=[](float x){return 116.27f+2.563f*expf(-sq((x+4)/16.5f))-.0021f*sq(x+4);};
 for(float offset:{.73f,3.56f,6.37f}){
  WalkProbe p({34,lane(34)+offset,.014f});
  for(int i=1;i<=71;i++){
   float x=34-i;
   p.go(x,lane(x)+offset,i==71);
  }
  p.report("gym bend");
  check(p.at(.014f,.008f)&&p.maxStep<.018f&&!p.airborne,"gym bend between ginkgo trees and the sculpture");
 }
 WalkProbe p({-7.54f,101.85f,.002f});
 p.go(-7.54f,132.53f,true);p.report("gym stairs");
 check(p.at(.82f)&&p.maxStep<.16f&&!p.airborne,"through the ginkgo gap to the top step of the gym");
 p.go(-7.54f,101.85f,true);
 check(p.at(0.f,.025f)&&!p.airborne,"return from the gym steps to the back of Lide Building");
 for(float x:{-51.74f,-49.5f,-46.72f}){
  WalkProbe avenue({x,45.33f,.013f});
  avenue.go(x,85.35f,true);
  check(avenue.at(.012f,.035f)&&!avenue.airborne,"west square avenue clear of new trees and boards");
 }
 WalkProbe junction({-62.55f,62.63f,0.f});
 junction.go(-15.17f,62.63f,true);
 check(junction.at(.054f,.036f)&&!junction.airborne,"from west wing along the road to the plaza");
}

