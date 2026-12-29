#pragma once
// Exercise the actual renderer with every playable character and two viewpoints.
void familyCheck(){
 firstPerson=false;mode=Mode::Walk;hideHud=true;
 for(int i=0;i<characterCount;++i){
  localSkin=i;
  player.warp(0);player.p={5.8f,9.7f,.09f};player.p.z=player.renderZ=terrain.floorZ(player.p,.3f);
  player.clock=1;player.facing=Pi;
  float z=bodyHeight[i];
  for(int k=0;k<2;++k){
   float yaw=k?.61f:0.f;
   V f=face(yaw),eye=player.p+up*(.534f*z)-f*(2.60f*z);
   scene.draw(width,height,{eye,f,right(yaw),3.26f,1});
   screenshot(700+i*2+k);
  }
  bool finite=true;firstPerson=false;
  for(int j=0;j<320;j++){
   player.update({true,false,false,false,j>123,j==63},1.f/120);
   avatar::pose(player,i);
   for(auto& m:avatar::palette)for(auto& row:m.a)for(float x:row)finite&=std::isfinite(x);
  }
  check(finite,"family skin matrices finite during walk, jump and sprint");
  firstPerson=true;player.pitch=1.27f;render(0,true);screenshot(710+i);
  firstPerson=false;check(glGetError()==GL_NO_ERROR,"family preview GL and first-person view");
 }
 localSkin=0;firstPerson=true;hideHud=false;player.warp(0);
}
