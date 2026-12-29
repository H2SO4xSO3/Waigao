#pragma once
// Shangmao Road, east of the gate. The first view looks west along the pavement.
void streetCheck(){
 firstPerson=true;hideHud=true;helpLeft=0;noticeLeft=0;mode=Mode::Walk;
 auto shot=[](int id,V p,float yaw,float pitch,float fov){
  player=Player{};player.p=p;player.renderZ=p.z;
  player.yaw=player.facing=yaw*Pi/180.f;player.pitch=pitch*Pi/180.f;
  fieldOfView=fov;
  auto cam=player.camera(.016f,true);
  if(p.z>5)player.pitch=0; // An aerial survey has no visible first-person body.
  scene.draw(width,height,cam);screenshot(id);
 };
 shot(600,{118,-7.22f,.038f},-90,1,64);
 shot(601,{86.15f,-8.02f,.038f},-99,1,63);
 shot(602,{60.7f,-14.59f,.038f},53,-7,70);
 shot(603,{106,-6,55},0,89.96f,56);
 shot(604,{90.75f,-7.6f,.038f},-97,0,61);
 shot(605,{104,-7.35f,.038f},-88,5,67);
 shot(606,{70.35f,-10.7f,.038f},-99,2,67);
 shot(607,{80,-13,21},0,73,59);
 shot(608,{81.45f,-8.73f,.038f},-100,-6,60);
 shot(609,{88,-18.35f,1.4f},-31,-4,60);
 shot(610,{148,-7.22f,.038f},-90,-2,64);
 shot(611,{92,-7.63f,.038f},-98,-6,65);
 auto start=[](float x,float y,float yaw){
  player=Player{};player.p={x,y,.038f};player.groundZ=player.renderZ=.038f;
  player.yaw=player.facing=yaw;
 };
 start(151,-7.40f,-Pi/2);
 bool level=true;
 for(int n=0;n<1800 && player.p.x>64.3f;n++){
  if(player.p.x<89.6f)player.yaw=-Pi/2-atanf(.176f);
  player.update({true,false,false,false,true},1.f/120);
  if(!player.grounded||fabsf(player.p.z-.038f)>.01f)level=false;
 }
 logline("Westbound walk reached %.3f %.3f %.3f",player.p.x,player.p.y,player.p.z);
 check(level&&player.p.x<=64.3f,"continuous east sidewalk up to gate bend");
 for(float x:{68.f,82.f,90.f,107.f,136.f,151.f}){
  float k=-26.2f+min(.176f*x,15.71f);
  start(x,k+3,0);
  for(int n=0;n<95;n++)player.update({true},1.f/60);
  logline("Fence contact at %.2f %.2f (%.2f from curb)",x,player.p.y,player.p.y-k);
  check(player.p.y<k+5.68f&&player.p.y>k+3.25f,"east fence and display cases block approach");
 }
 start(67,-26.2f+.176f*67+3,Pi);
 for(int n=0;n<100;n++)player.update({true},1.f/60);
 check(player.p.y>-26.2f+.176f*67+1.35f,"street tree trunk blocks approach");
 check(glGetError()==GL_NO_ERROR,"street views rendered");
}
