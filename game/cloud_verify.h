#pragma once
// Views near the sports grounds, market road, upper walkways and lobby. The
// same cameras are used in every quality tier for light and motion checks.
constexpr LightShot skyViews[]={
 {{116,259,1.74f},{41,251,33},62.f},
 {{105,229,1.72f},{125,342,61},64.f},
 {{8.26f,12.36f,1.67f},{-5.,75,32.5f},64.f},
 {{-2.44f,-37.95f,1.95f},{-.71f,.24f,10.5f},55.5f},
 {{34.4f,60.23f,1.61f},{-4.83f,65.72f,12.21f},54.f},
 {{-2.88f,58.33f,1.64f},{-.2f,72.44f,7.59f},64.f},
 {{88.82f,253,1.68f},{143.4f,214,62},63.f},
 {{-4,26.7f,1.63f},{-3,3.7f,37.7f},72.f},
 {{73.57f,265,1.77f},{147.51f,245,23.14f},56.4f},
 {{98.64f,304,1.89f},{63.6f,241.17f,23.952f},59.3f},
 {{60.14f,238.34f,2.35f},{64.82f,238.6f,94.4f},83.7f}
};
constexpr LightShot moonView={{93.8f,234.42f,1.82f},{158.9f,197.f,34.41f},63.7f};
constexpr LightShot backlit={{105.4f,256.f,1.82f},{29.1f,222.4f,38.1f},59.94f};
void cloudViews(){
 firstPerson=true;mode=Mode::Walk;hideHud=true;
 auto shoot=[](int id,int at,const LightShot& point){
  campusTime.set(at);lightShot(point);screenshot(id);
 };
 for(int i=0;i<int(std::size(skyViews));++i)shoot(910+i,570,skyViews[i]);
 for(int i=0;i<6;i++){
  int time[]={380,720,965,1060,1090,1260};
  int t=time[i];
  shoot(930+10*i,t,skyViews[0]);shoot(931+10*i,t,skyViews[2]);
  shoot(932+10*i,t,skyViews[4]);shoot(933+10*i,t,skyViews[7]);
  shoot(934+10*i,t,skyViews[8]);shoot(935+10*i,t,sunView);
 }
 for(int i=0;i<5;i++){
  shoot(990+i,1225+15*i,moonView);
  shoot(995+i,926+9*i,backlit);
 }
 shoot(1000,1260,moonView);
 shoot(1001,570,backlit);
 check(glGetError()==GL_NO_ERROR,"sky and foreground camera views");
}


void cloudCheck(){
 mode=Mode::Walk;firstPerson=true;hideHud=true;
 auto& cloud=scene.clouds;
 glActiveTexture(GL_TEXTURE0+11);glBindTexture(GL_TEXTURE_3D,cloud.volume);
 GLint slices=0;glGetTexLevelParameteriv(GL_TEXTURE_3D,0,GL_TEXTURE_DEPTH,&slices);
 constexpr int N=CloudField::voxels;
 vector<u8> voxels(N*N*N*4);
 glGetTexImage(GL_TEXTURE_3D,0,GL_RGBA,GL_UNSIGNED_BYTE,voxels.data());
 glActiveTexture(GL_TEXTURE0);
 double zVariance=0.;
 for(int i=0;i<N*N*N/2;i++)zVariance+=abs(voxels[i*4]-voxels[i*4+N*N*N*2]);
 check(slices==N&&zVariance/(N*N*N/2)>10.,"spatial noise varies through cloud depth");
 auto read=[&](int w,int h,bool ground=false){
  vector<u8> pixels(w*h*4);glReadBuffer(GL_BACK);
  glReadPixels(0,ground?0:height-h,w,h,GL_RGBA,GL_UNSIGNED_BYTE,pixels.data());
  return pixels;
 };
 auto delta=[](const vector<u8>& a,const vector<u8>& b){
  double d=0.;
  for(size_t i=0;i<a.size();i+=4)d+=abs(int(a[i+1])-int(b[i+1]));
  return d*4./a.size();
 };
 campusTime.set(570);
 lightShot(skyViews[0]);
 auto day=read(width,height/2);
 auto& dome=cloud.dome[cloud.current];
 vector<float> sample(dome.w*dome.h*4);
 glBindTexture(GL_TEXTURE_2D,dome.col);
 glGetTexImage(GL_TEXTURE_2D,0,GL_RGBA,GL_FLOAT,sample.data());
 int dense=0,thin=0,clear=0;bool finite=true;
 double darkest=10.,brightest=0.;
 for(size_t i=0;i<sample.size();i+=4){
  float t=sample[i+3];
  finite&=t>=0.f&&t<=1.f&&std::isfinite(sample[i]+sample[i+1]+sample[i+2]);
  if(t<.17f){
   dense++;
   darkest=min(darkest,double(sample[i+1]));brightest=max(brightest,double(sample[i+1]));
  }else if(t<.985f)thin++;else clear++;
 }
 logline("Dome clear %d thin %d dense %d, dense light range %.3f..%.3f",clear,thin,dense,darkest,brightest);
 check(finite&&dense>dome.w*dome.h/200&&thin>dome.w*dome.h/100&&clear>dome.w*dome.h/5,
       "finite in-scattering with opaque, translucent and clear sight lines");
 check(brightest>darkest+.14,"sun and self-shadow contrast in optically dense cloud");
 campusTime.toggle();campusTime.advance(20.);
 unsigned count=cloud.traces+cloud.strips+cloud.shadows;
 lightShot(skyViews[7]);lightShot(skyViews[0]);
 check(count==cloud.traces+cloud.strips+cloud.shadows,"turn in place reuses the frozen cloud volume");
 auto paused=read(width,height/2);
 check(delta(day,paused)<.05,"paused sky is stable after turning back");
 campusTime.toggle();
 vector<float> shade(cloud.shade.w*cloud.shade.h);
 float least=1.f,most=0.f,contrast=0.f;
 for(int minute=409;minute<1035;minute+=28){
  campusTime.set(minute);lightShot(skyViews[1]);
  glBindTexture(GL_TEXTURE_2D,cloud.shade.col);
  glGetTexImage(GL_TEXTURE_2D,0,GL_RED,GL_FLOAT,shade.data());
  auto [lo,hi]=std::minmax_element(shade.begin(),shade.end());
  least=min(least,*lo);most=max(most,*hi);contrast=max(contrast,*hi-*lo);
 }
 logline("Cloud shadow transmittance %.4f..%.4f, max ground contrast %.4f",least,most,contrast);
 check(least>=0.f&&least<.45f&&most>.92f&&most<=1.f&&contrast>.45f,"spatial cloud shadows cross the campus");
 // At 15:45 a shallow solar ray grazes a dense edge above the grass.
 // A small step must not displace all samples across the field at once.
 campusTime.set(944);campusTime.advance(.944);lightShot(backlit);
 auto turf=read(width,height/11,true);
 campusTime.advance(.138);lightShot(backlit);
 double shadeStep=delta(turf,read(width,height/11,true));
 logline("Track shadow step at 15:45 %.4f",shadeStep);
 check(shadeStep<2.2,"smooth ground lighting through a passing shadow");
 campusTime.set(1260);lightShot(skyViews[0]);
 check(delta(day,read(width,height/2))>45.,"night lighting on the cloud deck");
 glBindTexture(GL_TEXTURE_2D,cloud.shade.col);
 glGetTexImage(GL_TEXTURE_2D,0,GL_RED,GL_FLOAT,shade.data());
 check(*std::min_element(shade.begin(),shade.end())>=.52f,"softer moon shadowing after nightfall");
 campusTime.set(570);lightShot(skyViews[0]);
 check(delta(day,read(width,height/2))<.05,"time seek rebuilds the original field");
 vector<u8> last=day;
 double peak=0.;
 for(int j=0;j<128;j++){
  campusTime.advance(1./60);lightShot(skyViews[0]);
  auto current=read(width,height/2);peak=max(peak,delta(last,current));last.swap(current);
 }
 logline("Sky motion peak frame step %.4f over 128 frames; net displacement %.4f",peak,delta(day,last));
 check(peak<1.8&&delta(day,last)>.15,"continuous wind through consecutive lighting keys");
 check(cloud.strips>0&&cloud.epoch>=572.,"incremental refresh commits a complete key");
 // Keep the strips' output to compare to a single full pass for the same minute.
 glBindTexture(GL_TEXTURE_2D,cloud.dome[cloud.current].col);
 glGetTexImage(GL_TEXTURE_2D,0,GL_RGBA,GL_FLOAT,sample.data());
 int epoch=int(cloud.epoch);
 campusTime.toggle();campusTime.advance(676.);lightShot(skyViews[0]);
 check(delta(last,read(width,height/2))<.05,"freeze at a fractional minute");
 // A one-minute UI step from a fractional timestamp must be an exact seek,
 // independent of how far the next strip job happened to progress.
 int next=campusTime.value()+1;
 campusTime.set(next);lightShot(skyViews[0]);
 check(cloud.epoch==next&&cloud.rows==0&&cloud.timing.z==0,"paused minute step samples an exact key");
 campusTime.toggle();
 campusTime.set(epoch);lightShot(skyViews[0]);
 vector<float> full(sample.size());
 glBindTexture(GL_TEXTURE_2D,cloud.dome[cloud.current].col);
 glGetTexImage(GL_TEXTURE_2D,0,GL_RGBA,GL_FLOAT,full.data());
 double error=0.;
 for(size_t i=0;i<sample.size();i++)error+=fabsf(sample[i]-full[i]);
 check(error/sample.size()<.0001,"strip rendering agrees with a full integration");
 campusTime.set(1439);campusTime.advance(.991);lightShot(skyViews[0]);
 auto prior=read(width,height/2);campusTime.advance(.018);lightShot(skyViews[0]);
 check(campusTime.value()==0&&delta(prior,read(width,height/2))<.4,"clouds wrap across midnight");
 campusTime.set(1102);campusTime.advance(.121);lightShot(skyViews[0]);
 auto twilight=read(width,height/2);
 campusTime.set(1102);campusTime.advance(.159);lightShot(skyViews[0]);
 check(delta(twilight,read(width,height/2))<.4,"smooth handover from sunlight to moonlight");
 hud::draggingTime=true;campusTime.set(570);lightShot(skyViews[0]);
 auto preview=read(width,height/2);
 hud::draggingTime=false;lightShot(skyViews[0]);
 check(delta(preview,day)<5.&&delta(day,read(width,height/2))<.05,"slider preview and full resolution agree");
 check(glGetError()==GL_NO_ERROR,"volume and projection API state");
}
void cloudBenchmark(){
 firstPerson=true;mode=Mode::Walk;hideHud=true;
 const auto& shot=skyViews[10];
 auto route=[&](const char* label,int frames,int rate,bool drag){
  vector<double> times;double sum=0.;
  hud::draggingTime=drag;campusTime.rate=rate;campusTime.set(570);
  lightShot(shot);SwapBuffers(dc);glFinish();
  for(int i=0;i<frames;i++){
   double start=now();
   if(drag)campusTime.slide(float(i)/(frames-1));
   else campusTime.advance(1./60.);
   auto view=shot;view.aim.x+=21.3f*sinf(Tau*(i/float(frames)));
   lightShot(view);SwapBuffers(dc);glFinish();
   double t=1000.*(now()-start);
   sum+=t;times.push_back(t);
  }
  std::sort(times.begin(),times.end());
  logline("sky bench %s %dx%d n=%d mean=%.3f p95=%.3f p99=%.3f max=%.3f",
          label,width,height,frames,sum/frames,times[frames*95/100],times[frames*99/100],times.back());
  hud::draggingTime=false;
 };
 route("zenith",360,0,false);
 route("rapid",240,2,false);
 route("scrub",72,0,true);
 check(glGetError()==GL_NO_ERROR,"sky benchmark API");
}

// Accelerated campus time with a continuous 60 Hz camera and flag. Every
// frame goes through the normal sky, lighting and scene passes, including
// the moving shadow on the track. No recorded sky or control overlays.
void cloudMovie(){
 ready=active=true;muted=true;firstPerson=true;hideHud=true;
 changeMode(Mode::Walk);helpLeft=noticeLeft=0;
 vector<u8> pixels(4*width*height);
 HANDLE stream=GetStdHandle(STD_OUTPUT_HANDLE);
 int count=0;
 auto clip=[&](int frames,int start,int end,LightShot a,LightShot b){
  campusTime.set(start);
  for(int f=0;f<frames;f++){
   double t=double(f)/(frames-1);
   float u=ease(float(t));
   campusTime.minute=start+t*(end-start);
   player.clock+=1.f/60;
   lightShot({mix(a.eye,b.eye,u),mix(a.aim,b.aim,u),mix(a.fov,b.fov,u)});
   sendFrame(pixels,stream);count++;
  }
  check(glGetError()==GL_NO_ERROR,"volumetric time-lapse shot");
 };
 clip(300,561,585,
      {{117.8f,260,1.74f},{41,246,37.1f},62.4f},skyViews[0]);
 clip(300,684,723,
      {{5.1f,10.4f,1.7f},{-3.2f,75,30.1f},63.2f},
      {{-1.2f,11.45f,1.7f},{.79f,75,28.3f},60.7f});
 clip(270,925,962,backlit,
      {{104.5f,255,1.82f},{28.2f,229.4f,32.8f},57.4f});
 clip(300,1042,1063,
      {{38.6f,60.54f,1.66f},{-4.25f,66.6f,11.36f},53.36f},skyViews[4]);
 clip(300,1064,1111,skyViews[0],
      {{113.f,259,1.7f},{41,250,21.17f},55.4f});
 clip(330,1225,1286,moonView,
      {{92.61f,234.3f,1.82f},{158.9f,187.f,40.45f},62.7f});
 check(count==1800,"30 seconds of the campus sky");
 ready=active=false;
}
