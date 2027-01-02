#pragma once
#include "motion.h"
int issues=0;
void check(bool result,const char* label){
 if(!result)issues++;
 logline("%s  %s",result?"PASS":"FAIL",label);
}
// Reproduce edge contacts through Player::update at the same 120 Hz as play.
// Measure both displacement and velocity: clamping just the latter would hide
// a one-tick teleport on the seam itself.
void checkJumpSeams(bool stress=false){
 struct Path{V from;float degrees;};
 const Path routes[]={
  {{1.53f,42.1f,.05f},0},    // flag platform
  {{1.65f,62.6f,.05f},0},   // entrance stairs
  {{4.85f,24.5f,.05f},90},  // promenade curb
  {{58.75f,273,.05f},-90},   // track to stands
  {{94.1f,93.45f,.1f},180}, // table and net
  {{74.99f,25,.3f},180},    // door threshold and lintel
  {{23,-6.7f,.04f},0},      // east gate pavement
  {{46.38f,93.35f,4.27f},90},
  {{53.45f,267.7f,1.584f},0}, // downhill, north side of the rostrum
  {{53.45f,253.1f,1.584f},180}, // downhill, south side
  {{135.25f,253,.11f},90},      // grass to track
  {{74.99f,42,8.15f},0},
  {{3.9f,42.1f,.05f},0},    // flag platform corner
  {{22.1f,63.05f,.02f},-49}, // arc approach and lower threshold
  {{-22.1f,63.05f,.02f},49},
  {{7.15f,68.777f,1.127f},95},
  {{-7.15f,68.777f,1.127f},-95},
  {{-75.99f,84.46f,4.22f},0}, // western teaching wing, gallery and north portal
  {{-75.99f,98.25f,8.14f},0},
  {{-75.99f,115.6f,4.22f},0},
  {{-69.8f,110.25f,.02f},-90},
  {{-77.17f,119.60f,.30f},0}, // two stair directions
  {{-74.81f,126.25f,2.26f},180},
  {{14.2f,64.35f,0},0}, // step-like stone borders, both sides of the entrance
  {{-14.2f,64.35f,0},0},
  {{-79.58f,75.45f,.3f},-90},  // court fan, steps, flower and circular inlay
  {{-85.21f,75.45f,.07f},90},
  {{84.95f,36.94f,.07f},-90},
  {{-106.53f,76.72f,.07f},90},
  {{-112.67f,76.52f,.06f},-90},
  {{-77.1f,37.33f,.3f},-90},
  {{-98.16f,2.64f,.065f},-90},
  {{-7.54f,127.59f,.02f},0},    // gym steps and back lane
  {{-7.36f,132.63f,.82f},180},
  {{14.12f,119.33f,.014f},180},
  {{-47.68f,62.63f,.016f},90},  // square crossing
  {{-55.71f,63.08f,.014f},0},
  {{-93.55f,225.85f,.16f},0},   // dormitory central island and lawn
  {{-13.15f,248.15f,.16f},180},
  {{30.5f,8.25f,.04f},0},       // east and west lawn edges
  {{-30.5f,8.25f,.04f},0},
  {{0,69.16f,1.127f},180},      // down the new eight steps
  {{7.3f,58.5f,.06f},0}         // planter and side of stairs
 };
 constexpr float dt=1.f/120;
 float peak=0,lowest=0,takeoff=0,maxRise=0;
 int count=0,failures=0;
 const int focus[]={13,22,42,49,61,66,75,80,82,83,85,89,90,91,105,136,146};
 for(auto path:routes)for(int skew:{-1,0,1})for(int k=0;k<(stress?149:int(sizeof(focus)/sizeof(*focus)));k++){
  const int launch=stress?k:focus[k];
  Player p;p.p=path.from;p.yaw=p.facing=(path.degrees+skew*2.5f)*Pi/180;
  p.renderZ=p.p.z=terrain.floorZ(p.p,p.p.z+.29f);
  count++;
  for(int tick=0;tick<245;tick++){
   V old=p.p;
   p.update({true,false,false,false,true,tick==launch},dt);
   V d=p.p-old;
   float v=d.xy().len()/dt,forward=dot(d,face(p.yaw))/dt;
   peak=max(peak,v);lowest=min(lowest,forward);maxRise=max(maxRise,d.z);
   // A couple of mm/s tolerance for differencing float map coordinates.
   if(!(v<6.365f&&p.vel.xy().len()<6.351f&&forward>-1.f&&d.z<.348f&&p.vel.z<5.78f)){
    if(!failures)logline("seam failure from (%.2f,%.2f) skew=%d launch=%d tick=%d speed=%.3f dz=%.3f",
                         path.from.x,path.from.y,skew,launch,tick,v,d.z);
    failures++;break;
   }
   if(path.from.x==58.75f&&skew==0&&launch==66&&tick==66)takeoff=forward;
  }
 }
 logline("seam trials %d failures %d max XY %.5f min forward %.5f max rise %.4f",count,failures,peak,lowest,maxRise);
 check(!failures,"jumping at height seams never injects speed or launches backwards");
 check(takeoff>6.2f,"preserve takeoff speed at a curb");
}

#include "west_verify.h"
void motionCheck(bool stress=false){
 for(int i=0;i<nSpots;i++){
  Player p; p.warp(i);
  float push=0;terrain.slide(p.p,{},.32f,&push);
  auto c=p.camera(.01f,true);
  V start=p.p;
  Input in;
  // The two photo balconies start facing the outer railing, so walk backward
  // for a short step before meeting the opposite balcony barrier.
  bool balcony=i==15||i==16;
  in.w=!balcony;in.s=balcony;in.sprint=true;
  for(int j=0;j<120;j++)p.update(in,1.f/120);
  logline("spawn %d %.2f %.2f z%.3f push %.3f camera %.2f after 1s %.2f %.2f z%.3f",i+1,start.x,start.y,start.z,push,(c.eye-start).len(),p.p.x,p.p.y,p.p.z);
  check(push<.015f&&fabsf(start.z-spots[i].spawn.z)<.35f&&(p.p-start).len()>(balcony?2.28f:4.4f)&&fabsf(p.p.z-start.z)<.5f,balcony?"photo balcony, stable footing & clear return":"spawn, clear ground & forward travel");
 }
 auto walk=[](V at,float yaw,float duration,bool jump=false){
  Player p;p.p=at;p.yaw=p.facing=yaw;Input in;in.w=in.sprint=true;
  p.p.z=p.renderZ=terrain.floorZ(at,at.z+.32f);
  for(int j=0;j<int(duration*120);j++){in.jump=jump&&j==5;p.update(in,1.f/120);}
  logline("from %.2f %.2f to %.2f %.2f z%.3f",at.x,at.y,p.p.x,p.p.y,p.p.z);
  return p.p;
 };
 Player flag;flag.p={0,7,.06f};float nearest=100,peak=0;
 for(int i=0;i<1200;i++){
  flag.update({true,false,false,false,true},1.f/120);
  peak=max(peak,flag.p.z);nearest=min(nearest,(flag.p.xy()-V{0,49}).len());
 }
 logline("flag distance %.4f, peak %.4f",nearest,peak);
 check(nearest>=.388f&&nearest<.62f&&peak>.75f,"flag platform steps and pole collision");
 V b=walk({2,59,0},0,4);
 check(b.y>71&&b.y<72.65f&&b.z>.7f,"main steps and entrance door");
 V c=walk({0,-14,0},0,4);check(c.y<-.67f&&c.y>-1.2f,"brick name wall collision");
 V d=walk({23,-7,0},0,2.3f);check(d.y>6,"east gate crossing");
 V e=walk({94.1f,92.6f,0},Pi,1.2f);check(e.y>89.4f&&e.y<90,"table blocks movement");
 V f=walk({74.99f,25,8.14f},0,4);check(f.y>48&&f.z>8,"upper corridor and landing");
 V g=walk({48,93.35f,4.27f},0,1);check(g.y<95.45f&&g.y>94&&g.z>4,"bridge guardrail");
 V h=walk({0,12,0},0,.4f,true);check(h.z>.7f,"jump");
 V j=walk({0,12,0},0,1.3f,true);check(j.z<.1f,"landing");
 auto jumpTest=[](V pos){
  Player p;p.p=pos;p.p.z=terrain.floorZ(pos,pos.z+.32f);
  float start=p.p.z,maximum=start,ceiling=terrain.ceiling(p.p);
  p.renderZ=start;int frames=0;
  for(int i=0;i<130;i++){
   p.update({false,false,false,false,false,i==0},1.f/120);
   maximum=max(maximum,p.p.z);
   if(!p.grounded)frames++;
  }
  logline("jump at %.2f %.2f floor %.3f ceiling %.3f peak %.3f duration %.3fs",pos.x,pos.y,start,ceiling,maximum,frames/120.f);
  check(p.grounded&&fabsf(p.p.z-start)<.005f&&maximum+1.786f<ceiling,"landing & head clearance");
  return maximum-start;
 };
 float height=jumpTest({0,7,0});
 check(height>.96f&&height<1.02f,"standing jump height");
 check(jumpTest({74.99f,21.90f,.3f})<.73f,"doorway lintel limits jump");
 Player run;run.p={94.1f,93.4f,.068f};run.facing=run.yaw=Pi;
 for(int i=0;i<155;i++)run.update({true,false,false,false,true,i==42},1.f/120);
 logline("table running jump ended at y=%.2f z=%.2f",run.p.y,run.p.z);
 check(run.p.y<86.56f,"sprinting jump over table");
 for(float s:{-1.f,1.f}){
  V podium=walk({53.45f,260.4f+12.2f*s,.06f},s>0?Pi:0,1.13f);
  check(fabsf(podium.z-1.584f)<.03f&&fabsf(podium.y-260.4f)<6.5f,"rostrum side stairs");
  V tiers=walk({56.15f,260.4f+24.41f*s,.05f},-Pi*.5f,1.72f);
  check(tiers.x<46.55f&&tiers.z>3.85f,"west stand end stairs to upper tier");
 }
 // Cross each new district using the normal 120 Hz player solver.
 // Both width samples must stay on the intended heading, including at kerbs.
 auto traverse=[](V from,V to,const char* label){
  Player p;
  p.p=from;p.p.z=p.renderZ=terrain.floorZ(from,from.z+.31f);
  V d=to-from;float len=d.len();V axis=d.unit();
  p.yaw=p.facing=atan2f(d.x,d.y);
  float error=0,maxRise=0;
  for(int i=0;i<int(120*(len/5.f+1.f))&&dot(p.p-from,axis)<len-.06f;i++){
   float before=p.p.z;
   p.update({true,false,false,false,true},1.f/120);
   V delta=(p.p-from).xy();
   error=max(error,(delta-axis*dot(axis,delta)).len());
   maxRise=max(maxRise,fabsf(p.p.z-before));
  }
  bool good=dot(p.p-from,axis)>len-.088f&&error<.021f&&maxRise<.22f;
  if(!good)logline("Stopped %.2f %.2f height %.3f drift %.3f change %.3f",p.p.x,p.p.y,p.p.z,error,maxRise);
  check(good,label);
 };
 for(float edge:{-.674f,.674f}){
  traverse({-43.2f,205+edge},{30.4f,205+edge},"sports hall north road to dormitory turn");
  traverse({37.25f+edge,119},{37.25f+edge,347},"straight north from gym past stands to riverside");
  traverse({37.25f+edge,347},{37.25f+edge,119},"straight south past stands to gym");
  traverse({23.51f,248.15f+edge},{43.57f,248.15f+edge},"dormitory portal to stand forecourt");
  traverse({144.63f+edge,119},{144.63f+edge,332},"washroom lane into middle of eastern straight");
  traverse({-123.05f,153.27f+edge},{-43.2f,153.27f+edge},"open lane between canteen and supermarket");
  traverse({-43.2f,153.27f+edge},{-123.05f,153.27f+edge},"westbound through former link");
  traverse({-54+edge,119},{-54+edge,181.1f},"north through former annex");
  traverse({-43.52f,167+edge},{-63.92f,167+edge},"west gym door to shop apron");
  traverse({-46.13f,163.71f+edge},{-66.86f,163.71f+edge},"supermarket entry");
  traverse({61.87f+edge,212.5f},{61.87f+edge,337.6f},"full western sprint run-out");
  traverse({80.64f+edge,209.09f},{80.64f+edge,217.83f},"throwing circle to jumping runway");
  traverse({-47.64f,130.515f+edge},{-62.55f,130.515f+edge},"approach to second canteen");
  traverse({54,109.84f+edge},{144.42f,109.84f+edge},"table tennis avenue to east lane");
  traverse({144.6f+edge,109.85f},{144.6f+edge,186},"walkway in front of shelter and washroom");
  traverse({edge,119.51f},{edge,101.2f},"north door steps clear of planters");
  traverse({37.f,167+edge},{25.14f,167+edge},"eastern hall steps");
  traverse({-44.12f,167+edge},{-35.15f,167+edge},"western hall steps");
  traverse({103.98f+edge,109.84f},{103.98f+edge,192.52f},"both court gates from avenue to southern arc");
  traverse({103.98f+edge,192.52f},{103.98f+edge,109.84f},"from track through both north and south gates");
  traverse({65.45f+edge,181.4f},{65.45f+edge,186.76f},"western court mesh gate");
  traverse({-54,.3725f+edge},{-74.82f,.3725f+edge},"south teaching garden stair through portico");
  traverse({-74.82f,.3725f+edge},{-54,.3725f+edge},"garden path back to south avenue");
  traverse({-52,75.45f+edge},{-83.f,75.45f+edge},"west tower entrance and central arcade");
  traverse({51,36.951f+edge},{82.f,36.951f+edge},"east tower entrance and central arcade");
  traverse({-141,76.44f+edge},{-114.22f,76.44f+edge},"west annexe passage into the garden");
  traverse({140,37.94f+edge},{113.34f,37.94f+edge},"east annexe passage into the garden");
  traverse({-130,2.503f+edge},{-99.94f,2.503f+edge},"southwest annexe passage into the garden");
 }
 for(float x:{-117.34f,116.34f,-102.341f}){
  float y=x>0?35.8725f:x< -110?74.3725f:.3725f;
  for(int j=0;j<5;j++){
   float z=.30f+3.92f*j;
   traverse({x,y-12.25f,z},{x,y+12.25f,z},"five-level bridge clear between both wings");
  }
 }
 check(terrain.arm({0,-2,1.5},face(0),5)<1.5f,"camera against name wall");
 for(int i=0;i<4;i++){
  Player p;p.warp(0);p.yaw=0;
  Input in;in.w=i==0;in.a=i==1;in.s=i==2;in.d=i==3;V s=p.p;
  for(int j=0;j<120;j++)p.update(in,1.f/120);
  check(dot(p.p-s,face(-Pi*.5f*i))>2.08f,"W / A / S / D relative to camera");
 }
 checkNewWalks();
 checkFootpaths();
 // Check real step heights and both sloped routes, not just the top and bottom.
 float last=.054f;
 bool levels=true;
 for(int i=0;i<8;i++){
  float h=terrain.floorZ({1.2f,63.82f+(i+.5f)*.364f,0},1.21f);
  levels=levels&&fabsf(h-last-.134f)<.003f;last=h;
 }
 check(levels&&fabsf(last-1.127f)<.004f,"eight continuous Lide Building treads");
 for(int sign:{1,-1}){
  for(float y:{2.56f,7.45f,11.67f}){
   V a=walk({sign*18.8f,y,.055f},sign*Pi/2,4.f);
   check(fabsf(a.x)>43&&fabsf(a.y-y)<.01f&&a.z<.09f,"cross road behind guard posts");
  }
 }
 bool clear=true;
 for(V dir:{V{-88,201.7f},V{-88,250},V{-8,225.4f},V{-8,270.9f}})for(int sign:{-1,1}){
  V center=dir+V{0,sign*10.552f,2};
  V extent{3.05f,1.202f,1.737f};
  terrain.query(center-extent,center+extent,[&](const Triangle& t){clear=false;});
 }
 check(clear,"all eight long dormitory facades clear of false entrance canopies");
 for(V pos:{V{-88,225.85f},V{-8,248.15f}})for(int sign:{-1,1}){
  V crossYard=walk({pos.x+sign*36.4f,pos.y,.05f},-sign*Pi*.5f,2.15f);
  check(fabsf(crossYard.x-pos.x)<24&&fabsf(crossYard.y-pos.y)<.01f&&crossYard.z<.2f,"dormitory end passage open");
 }
 // The school road stays level through each bridge. Check every real
 // riser at two lateral offsets, then go down, across and up in both directions.
 for(float side:{-.82f,.82f}){
  auto both=[&](V a,V b,const char* label){
   traverse(a,b,label);
   traverse(b,a,label);
  };
  both({-63.34f,93.35f+side,.785f},{-41.65f,93.35f+side,.785f},"west gallery across the school road");
  both({41.64f,93.35f+side,.785f},{68.65f,93.35f+side,.785f},"east gallery to pavilion");
  both({68.65f+side,65.21f,.785f},{68.65f+side,93.35f,.785f},"pavilion to east classrooms");
  both({61.1f,75.54f+side},{72.96f,75.54f+side},"cross beneath return gallery");
  for(float s:{-1.f,1.f}){
   both({s*49.52f+side,84.32f},{s*49.52f+side,103.8f},"underpass along school road");
   for(V yard:{V{-88,225.85f},V{-8,248.15f}}){
    float depth=yard.x>-10&&s>0?44.73f:42.14f;
    both({yard.x+s*23.81f,yard.y+side},{yard.x+s*depth,yard.y+side},"apartment porch across paved approach");
   }
  }
  for(float y:{204.91f,232.16f,288.64f})
   both({37.25f,y+side},{59.08f,y+side},"west track gate from through road");
  // Sweep the edges of the planting, not only the centre of each road.
  // Walk to the three north doors and back, then along the outer running lane.
  for(float x:{-23.f,-5.f,13.f})
   both({x+side*2,207.67f},{x+side*2,199.92f},"north exit between the two planters");
  both({-43.82f,204.91f+side*3},{33.37f,204.91f+side*3},"both verges of the north road");
  both({37.25f+side*3.2f,126.25f},{37.25f+side*3.2f,342.43f},"edge of road behind stand");
  both({57.64f+side,211.87f},{57.64f+side,337.61f},"outer running lane by poplars");
  both({-59.37f+side,122.67f},{-59.37f+side,178.09f},"continuous forecourt past both shops");
  both({-53.16f+side,117.52f},{-53.16f+side,188.f},"western kerb to the dormitory bend");
  both({-50.57f+side,117.52f},{-50.57f+side,266.40f},"through road between shops and dormitories");
  // The return walk is along the wall, inside the trees. Check both
  // edges through the old window planters and past the projecting steps.
  both({-38.02f+side*1.27f,123.4f},{-38.02f+side*1.27f,204.65f},"inner pavement through the former planters");
  both({-35.91f+side*1.54f,135.2f},{-35.91f+side*1.54f,156.82f},"south windows to west apron");
  both({-35.91f+side*1.54f,177.4f},{-35.91f+side*1.54f,198.86f},"north windows to west apron");
  both({-51.42f+side*4.6f,116.55f},{-51.42f+side*4.6f,192.2f},"west concrete between both kerbs");
  both({-46.02f+side*.43f,146.54f},{-46.02f+side*.43f,208.8f},"outside shoulder from bins to north road");
  both({-37.95f+side*.63f,157.81f},{-51.4f+side*.63f,147.24f},"diagonal exit from the shaded walk");
  both({-52.45f+side*3.28f,117.1f},{-52.45f+side*3.28f,178.24f},"both kerbs of the west road");
  both({-51.62f,204.91f+side*3.07f},{-38.3f,204.91f+side*3.07f},"north intersection across former median");
  both({-61.09f,130.515f+side*1.8f},{-47.65f,130.515f+side*1.8f},"canteen across the concrete to the hedge");
  both({-68.04f,153.269f+side*2.59f},{-36.97f,153.269f+side*2.59f},"cross path between canteen and shop");
  both({-65.67f,163.714f+side*2.22f},{-37.52f,163.714f+side*2.22f},"shop across the walk to gym west doors");
  for(float y:{157.74f,161.23f,172.86f,176.67f})
   both({-52.45f,y+side*.53f},{-37.52f,y+side*.53f},"west door across both sides of the square wells");
  both({-48.f+side*4.38f,199.37f},{-48.f+side*4.38f,279.05f},"outer edges past all four dorm gables");
  both({-48.f+side*1.39f,198.76f},{-48.f+side*1.39f,279.05f},"centre of former dormitory median");
  both({-45.53f+side*.50f,102.58f},{-47.74f+side*.50f,116.68f},"brick bend from west gallery");
  both({-48.1f+side,96.f},{-52.04f+side,124.f},"bend from main bridge to canteen");
  for(int i=0;i<5;i++){
   float d=(i+.5f)*.354f,expected=.185f+.15f*i;
   auto tread=[&](float x,float y){return fabsf(terrain.floorZ({x,y},1.f)-expected)<.009f;};
   for(float s:{-1.f,1.f})
    check(tread(s*(45.28f-d),93.35f+side)&&tread(s*(55.48f+d),93.35f+side),"five granite risers on each approach");
   check(tread(68.65f+side,72.41f-d)&&tread(68.65f+side,79.32f+d),"return gallery granite risers");
  }
 }
 for(float sign:{-1.f,1.f}){
  traverse({-47.736f,198.f-81.f*sign},{-47.736f,198.f+81.f*sign},"former tree centres along the full west road");
  traverse({-44.5f-7.f*sign,204.74f},{-44.5f+7.f*sign,204.74f},"unbroken turn at gym northwest corner");
 }
 for(V tree:{V{-41.25f,159.61f},V{-41.53f,174.48f}}){
  // Measure closest approach throughout a sprint. A player can slide off
  // either side after contact, so the final position alone is ambiguous.
  for(int k=0;k<8;k++){
   Player runner;
   runner.yaw=runner.facing=k*Pi/4;
   runner.p=tree-face(runner.yaw)*1.4f+up*.062f;
   float nearest=2.f;
   for(int step=0;step<96;step++){
    runner.update({true,false,false,false,true},1.f/120);
    nearest=min(nearest,(runner.p.xy()-tree).len());
   }
   check(nearest>.449f&&nearest<.519f,"tree contact within collar at eight approach angles");
  }
 }
 for(float y:{214.62f,223.17f,295.83f,326.6f}){
  V stop=walk({56.33f,y},-Pi*.5f,.88f);
  check(stop.x>54.25f&&stop.x<54.47f,"west mesh stops player");
 }
 V eastFence=walk({147.5f,268.91f},Pi*.5f,.86f,true);
 check(eastFence.x>149.77f&&eastFence.x<150.1f,"jump cannot pass east fence");
 V northFence=walk({111.76f,358.32f},0,1.2f);
 check(northFence.y>361.53f&&northFence.y<361.88f,"north mesh after outside lane");
 for(float s:{-1.f,1.f}){
  V stop=walk({s*59.37f,93.35f,.785f},s<0?Pi:0,.8f);
  check(fabsf(stop.y-93.35f)>1.45f&&fabsf(stop.y-93.35f)<1.84f,"tiled gallery parapet");
 }
 checkJumpSeams(stress);
 logline("motion failures: %d",issues);
}
