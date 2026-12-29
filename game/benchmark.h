#pragma once
// Offline measurement. The scene camera follows real input, the same two 120 Hz
// simulation ticks per frame in every run. glFinish bounds each latency sample.
// This is an uncapped renderer test, not a measurement of the monitor's presentation time.
void benchmark(bool chase=false){
 struct Route{const char* id;V feet;float yaw,turn,pitch;};
 const Route routes[]={
  {"gate",{-1.8f,7.4f,.08f},0,.23f,-.085f},
  {"court",{-109.76f,75.26f,.17f},Pi*.5f,-.27f,.03f},
  {"turn",{-46.05f,59.82f,.015f},Pi*.5f,-3.45f,-.127f},
  {"bridge",{-75.99f,65.45f,.31f},0,.015f,.065f},
  {"gym",{20.2f,116.6f,.02f},-1.165f,.22f,-.185f},
  {"shade",{-108.7f,225.85f,.095f},Pi*.5f,-.24f,.043f}
 };
 constexpr int N=150;
 vector<double> all,physics,cpu,light,regular;
 auto stats=[](const char* name,vector<double> times){
  if(times.empty())return;
  std::sort(times.begin(),times.end());double m=0;int n=times.size(),slow=0;
  for(double t:times){m+=t;slow+=t>8.3333;}
  logline("bench %s n=%d mean=%.3f p50=%.3f p95=%.3f p99=%.3f max=%.3f over8=%d",name,n,m/n,times[n/2],times[n*95/100],times[n*99/100],times.back(),slow);
 };
 logline("benchmark %dx%d sync=0 MSAA=%d",width,height,scene.samples);
 logline("view %s",chase?"third":"first");
 firstPerson=!chase;mode=Mode::Walk;helpLeft=0;noticeLeft=0;hideHud=false;
 for(auto r:routes){
  player=Player{};player.p=r.feet;
  player.p.z=player.renderZ=terrain.floorZ(r.feet,r.feet.z+.32f);
  player.yaw=player.facing=r.yaw;player.pitch=r.pitch;fieldOfView=71;
  vector<double> latency;
  for(int i=0;i<26;i++){render(1.f/60,i==0);SwapBuffers(dc);}
  glFinish();
  for(int i=0;i<N;i++){
   unsigned shadows=scene.shadowPasses;double start=now();
   campusTime.advance(1./60);
   player.yaw=r.yaw+r.turn*sinf(Tau*i/N);player.pitch=r.pitch+.053f*sinf(2*Tau*i/N);
   player.update({true,false,false,false,true,i==72},1.f/120);
   player.update({true,false,false,false,true},1.f/120);
   auto sim=now();
   render(1.f/60,false);
   auto finish=now();
   SwapBuffers(dc);glFinish();
   double dt=(now()-start)*1000;
   physics.push_back((sim-start)*1000);cpu.push_back((finish-sim)*1000);
   all.push_back(dt);latency.push_back(dt);
   (shadows!=scene.shadowPasses?light:regular).push_back(dt);
  }
  stats(r.id,latency);
 }
 stats("physics",physics);stats("submit",cpu);stats("shadows",light);stats("cached",regular);stats("total",all);
 check(glGetError()==GL_NO_ERROR,"bench graphics API");
}

