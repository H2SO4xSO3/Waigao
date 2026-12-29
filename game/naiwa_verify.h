#pragma once
void setupActorShot(float angle,float facing,float distance=2.79f,float pitch=.128f,V p={-1.85f,25.68f,.055f}){
 player=Player{};player.p=p;
 player.p.z=player.renderZ=player.groundZ=terrain.floorZ(player.p,p.z+.21f);
 player.yaw=angle;player.facing=facing;player.pitch=pitch;
 player.dist=player.wantDist=distance;
}
// Reproduce the supplied oblique gate view from the plaque, roof corners and
// post locations. The second take mirrors the camera across the centre line.
void gateFrames(){
 firstPerson=true;mode=Mode::Walk;hideHud=true;noticeLeft=helpLeft=0;
 for(int i=0;i<2;i++){
  float s=i?-1.f:1.f;
  setupActorShot(s*.701f,0,3.4f,.1775f,{14.7647f*s,-8.8459f,1.636f});
  auto view=player.camera(0,true);
  view.eye.z=3.299f;view.yscale=1.f/tanf(71.f*Pi/360);
  scene.draw(width,height,view);screenshot(260+i);
 }
 check(glGetError()==GL_NO_ERROR,"east and west mirrored gate angles");
}
void frogFrames(){
 firstPerson=false;mode=Mode::Walk;hideHud=true;noticeLeft=helpLeft=0;
 auto shoot=[](int n){render(0,true);screenshot(n);};
 const float heading=Pi-.665f;
 for(int i=0;i<8;i++){
  setupActorShot(heading+Pi+i*Tau/8,heading,2.47f,.034f);
  shoot(220+i);
 }
 setupActorShot(0,Pi,2.63f,.048f);shoot(228);
 setupActorShot(.2f,.2f,4.05f,.067f);shoot(229);
 setupActorShot(0,0,2.88f,.104f);
 for(int i=0;i<285;i++){
  player.yaw=0;
  player.update({true,false,false,false,i>=70,i==141},1.f/120);
  if(i==54||i==93||i==127||i==162||i==183||i==238){
   int k=i==54?0:i==93?1:i==127?2:i==162?3:i==183?4:5;
   for(int j=0;j<2;j++){
    player.yaw=j?Pi-.55f:-Pi*.5f;
    shoot(230+k*2+j);
   }
  }
 }
 setupActorShot(-.17f,Pi-.12f,2.665f,.136f);shoot(242);
 setupActorShot(-.041f,Pi-.023f,2.69f,.14f);player.p.x=-.04f;shoot(243);
 setupActorShot(-.24f,Pi-.205f,2.62f,.147f,{-98.49f,75.37f,.079f});shoot(244);
 setupActorShot(-.21f,Pi-.15f,2.79f,.129f,{-6.76f,53.3f,.055f});shoot(245);
 setupActorShot(.045f,Pi-.132f,2.71f,.08f,{-1.2f,32.2f,.04f});
 player.salute=1;shoot(246);player.yaw+=.34f;shoot(247);
 setupActorShot(.051f,Pi-.11f,2.57f,.143f,{.574f,54.6f,.06f});shoot(248);
 setupActorShot(-.22f,Pi-.028f,2.76f,.135f,{-97.65f,75.40f,.12f});player.salute=1;shoot(249);
 firstPerson=true;
 for(int i=0;i<6;i++){
  setupActorShot(.02f,0,3.4f,.25f+i*.242f);
  if(i==5){player.gait=1;player.running=1;player.phase=.61f;}
  shoot(250+i);
 }
 for(int i=0;i<2;i++){
  float s=i?1.f:-1.f;
  setupActorShot(s*.809f,0,3.4f,.061f,{16.87f*s,-6.054f,.01f});
  shoot(256+i);
  setupActorShot(-s*.02f,0,3.4f,.046f,{22.08f*s,-11.89f,.04f});
  shoot(258+i);
 }
 gateFrames();
 check(glGetError()==GL_NO_ERROR,"Naiwa and gate captures");
}

void checkFrog(){
 auto saved=player;bool wasFirst=firstPerson;
 ready=true;active=true;firstPerson=true;mode=Mode::Walk;player.warp(0);
 auto tap=[](int k){SendMessageW(window,WM_KEYDOWN,k,0);SendMessageW(window,WM_KEYUP,k,0);};
 auto init=player;
 tap('C');
 check(photo.active&&!firstPerson&&fabsf(delta(player.yaw,player.facing))>3.13f,"front camera at rest");
 tap('B');
 for(int k=0;k<90;k++)walkTick(1.f/120);
 avatar::pose(player);
 auto landmark=[](int j){return avatar::frames[j](avatar::pivot[j])-player.p;};
 auto high=landmark(avatar::HAND),low=landmark(avatar::HAND2);
 logline("pose hand %.3f, %.3f, %.3f, low %.3f",high.x,high.y,high.z,low.z);
 check(player.salute>.96f&&high.z>low.z+.297f&&fabsf(high.x)>.61f,"left palm raised and other hand held over belly");
 tap('C');
 check(!photo.active&&firstPerson&&player.yaw==init.yaw&&player.pitch==init.pitch,"C restores the first person gaze");
 tap('B');
 check(photo.active&&player.poseTime>1,"B from first person directly previews the reference stance");
 SendMessageW(window,WM_KEYDOWN,'W',0);
 for(int k=0;k<46;k++)walkTick(1.f/120);
 SendMessageW(window,WM_KEYUP,'W',0);
 check(!photo.active&&firstPerson&&player.yaw==init.yaw&&player.p.y>init.p.y+.45f,"resume movement in the original direction");
 ready=false;active=false;noticeLeft=helpLeft=0;
 // Check GPU skinning by isolating the contribution of the actor.
 firstPerson=false;setupActorShot(0,Pi,2.83f,.074f,{-1.86f,20.35f,.045f});
 auto view=player.camera(0,true);
 std::vector<u32> a(width*height),b(a.size());
 scene.draw(width,height,view);glReadBuffer(GL_BACK);
 glReadPixels(0,0,width,height,GL_RGBA,GL_UNSIGNED_BYTE,a.data());
 view.alpha=0;scene.draw(width,height,view);
 glReadPixels(0,0,width,height,GL_RGBA,GL_UNSIGNED_BYTE,b.data());
 // Keep the daylight RGB test. At night compare chroma relative to
 // brightness, with a floor so black and near-neutral pixels cannot pass.
 const int whiteFloor=128+int(127.f*Daylight{}.daylight+.5f);
 int lo=height,hi=0,num=0,yellow=0,x0=width,x1=0;
 for(int i=0;i<int(a.size());i++)if(a[i]!=b[i]){
  lo=min(lo,i/width);hi=max(hi,i/width);x0=min(x0,i%width);x1=max(x1,i%width);num++;
  int r=a[i]&255,blue=(a[i]>>16)&255;
  yellow+=int((r-blue)*255>56*max(r,whiteFloor));
 }
 logline("Frog screen box %dx%d of %dx%d, area %d, yellow %d",x1-x0,hi-lo,width,height,num,yellow);
 check(num>.052f*width*height&&hi-lo>height*.56f&&hi-lo<height*.88f&&lo>8&&hi<height-8&&yellow>num*.51f,
       "full gold character, feet to crown visible without clipping");
 // Look down at normal field of view and measure both the hands and cream belly.
 firstPerson=true;player.pitch=1.46f;view=player.camera(0,true);
 scene.draw(width,height,view);glReadPixels(0,0,width,height,GL_RGBA,GL_UNSIGNED_BYTE,a.data());
 firstPerson=false;scene.draw(width,height,view);glReadPixels(0,0,width,height,GL_RGBA,GL_UNSIGNED_BYTE,b.data());
 int visible=0,centre=0,top=0;
 for(int i=0;i<int(a.size());i++)if(a[i]!=b[i]){
  u32 c=a[i];int r=c&255,g=(c>>8)&255,blue=(c>>16)&255;
  int scale=max(r,whiteFloor);
  if((r-blue)*255>52*scale&&(g-blue)*255>24*scale){
   visible++;centre+=int(i/width<height/3&&abs(i%width-width/2)<width/12);
   top+=int(i/width>height*3/4);
  }
 }
 logline("look down gold pixels %d at centre %d top %d",visible,centre,top);
 check(visible>.124f*width*height&&centre>.037f*width*height&&top<.008f*width*height,
       "first-person chest and hands visible below the horizon");
 bool stable=true;float reach=0,detMin=100;
 player.warp(0);
 for(int i=0;i<735;i++){
  player.yaw=.135f*sinf(4*i/120.f);
  player.update({i>10,false,false,false,i>130,i==235||i==371},1.f/120);
  avatar::pose(player);
  for(auto& m:avatar::frames){
   float determinant=dot(cross(m.x,m.y),m.z);
   stable&=std::isfinite(determinant)&&std::isfinite(m.p.len())&&determinant>.026f;
   detMin=min(determinant,detMin);
  }
  for(int k=0;k<2;k++){
   auto ankle=landmark(avatar::FOOT+k);
   reach=max(reach,ankle.len());stable&=ankle.len()<.75f;
  }
 }
 logline("735 ticks, max ankle span %.3f, min determinant %.4f",reach,detMin);
 check(stable&&reach>.32f,"stable skin transforms through walking, sprint, jump and landing");
 check(avatar::full.count>avatar::proxy.count&&avatar::proxy.count>0&&glGetError()==GL_NO_ERROR,"full and reduced skin buffers uploaded");
 for(float side:{-1.f,1.f}){
  bool clear=true;
  for(float x:{19.012f,19.62f,21.f,22.106f,24.f,25.f}){
   Player p;p.p={side*x,-3.62f,.02f};p.p.z=terrain.floorZ(p.p,.25f);
   for(int k=0;k<65;k++)p.update({true,false,false,false,true},1.f/120);
   if(!(p.p.y>-.98f&&fabsf(p.p.x-side*x)<.02f))logline("gate %.3f stopped at %.3f %.3f",side*x,p.p.x,p.p.y);
   clear&=p.p.y>-.98f&&fabsf(p.p.x-side*x)<.02f;
  }
  check(clear,side<0?"west former motor and boom area traversable":"east former motor and boom area traversable");
 }
 player=saved;firstPerson=wasFirst;
}
// Deterministic 30 fps clip of the live skin. Leave vertical root motion intact;
// Blender actors run on the spot, making the clip usable at any location.
void exportRig(){
 firstPerson=false;
 setupActorShot(0,0,3.4f,0,{-1.85f,13.46f,.055f});
 float ground=player.p.z,apex=0,maximum=0;
 FILE* f=_wfopen(L"work/play/naiwa_pose.bin",L"wb");
 if(!f)fail("Could not write pose sample");
 bool ok=true;
 for(int n=1;n<=240;n++){
  if(n==166)player.poseTime=1.78f;
  for(int k=0;k<4;k++){
   player.update({n>=37&&n<=140,false,false,false,n>=77,n==97&&k==0},1.f/120);
  }
  avatar::pose(player);
  apex=max(apex,player.p.z-ground);
  maximum=max(maximum,player.salute);
  for(auto m:avatar::palette){
   m.a[0][3]-=player.p.x;m.a[1][3]-=player.p.y;m.a[2][3]-=player.grounded?player.p.z:player.launchZ;
   ok&=fwrite(&m,sizeof(m),1,f)==1;
  }
 }
 ok&=fclose(f)==0;
 logline("240 in-place animation frames, jump %.3f m, final Y %.2f, pose %.3f",apex,player.p.y,maximum);
 check(ok&&apex>.9f&&maximum>.98f&&player.p.y>29&&player.grounded,"Blender pose sequence exported");
}


