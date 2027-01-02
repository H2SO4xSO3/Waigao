#pragma once
// Fixed ground and oblique views for the campus survey and geometry regressions.
constexpr LightShot districtViews[]={
 {{69.75f,252.1f,1.81f},{49.25f,268.3f,2.81f},26},
 {{145,122,54},{-9,122,7.56f},31.35f},
 {{102.25f,249,55},{8.625f,248.8f,1.77f},35.7f},
 {{81,151,31.7f},{147,151,2.05f},33.71f},
 {{15,34.9f,25},{75,35.35f,10.25f},30.75f},
 {{-79.5f,74.38f,44.75f},{-116.88f,74.38f,12.11f},33.65f},
 {{-180,54.3f,39.5f},{-122,74.8f,10.13f},34.1f},
 {{196,111,72},{91,118,2},39.8f},
 {{-1.4f,219,141},{-1.4f,226.8f,0},36.31f},
 {{103.75f,260.4f,8.84f},{49.25f,260.4f,2},33.5f},
 {{-0.7f,117.4f,1.72f},{0,100,4.5f},50.1f},
 {{56,167,9},{23,167,8},48},
 {{-45.43f,167,2.3f},{-33,167,4.75f},69},
 {{37.25f,215,1.75f},{37.25f,269,4},55},
 {{143.66f,127,1.7f},{148.34f,143,2.1f},63},
 {{-45,74.59f,1.72f},{-76,74.3f,5.75f},44.5f},
 {{-93,74,8},{-117,74,9},43},
 {{128,77,39},{113,150,0},52},
 {{124,110,1.71f},{75,110,3.4f},62},
 {{21,205,1.73f},{-38,205,4.7f},59},
 {{30,123,3.5f},{-18,111,4.43f},57},
 {{157,9,30},{116,38,10},51},
 {{-149,-10,41},{-98,0,12},50},
 {{32,247,1.83f},{21,249,6},64},
 {{43,160,1.67f},{23,167,5.7f},61},
 {{107,140,2},{149,151,2.6f},47},
 {{7.5f,109,1.74f},{0,100,3.66f},60},
 {{112,101,2},{86,94,1},61},
 {{52.55f,265.5f,3.3f},{49.45f,281,3.3f},51},
 {{99,158,14},{149,168,1.9f},26},
 {{143.88f,160,1.86f},{147.32f,167.92f,2.51f},61},
 {{37.25f,283,1.75f},{37.25f,234,3.9f},56},
 {{46,209,30},{10,255,2},51},
 {{58.3f,96,17},{95.4f,103,0},42},
 {{97.25f,254,7.2f},{49.25f,261.2f,3.2f},27.55f},
 {{-1,128,8.2f},{0.25f,100.4f,8.1f},50.3f},
 {{-45.1f,166.9f,13},{-33,166.9f,8},72},
 {{56.51f,242,1.7f},{53.05f,255,2.35f},59},
 {{51.63f,245,3.4f},{52.25f,274,2.8f},56},
 {{-44.5f,74.5f,21},{-76,74.5f,8.5f},48.6f},
 {{53.5f,36.71f,1.79f},{75,36,4.97f},54.7f},
 {{-146.5f,74.7f,3.68f},{-122,74.5f,3.5f},59},
 {{-127,76.49f,1.72f},{-95,76.49f,1.9f},58},
 {{90,36,32},{122,36,11.5f},44},
 {{166,65,42},{114,37,12},37.13f},
 {{26.5f,36.7f,24},{75,37,8.7f},37},
 {{82,110,4.1f},{134,109.8f,2.43f},51.5f},
 {{144.6f,145.2f,1.65f},{149,170,2.22f},55},
 {{22.35f,34.59f,36},{75,36,9.8f},32.6f},
 {{39,196,32},{-13,221,1.6f},39.6f},
 {{-101.82f,74.38f,3.27f},{-115.13f,74.38f,4.59f},48.6f},
};
// Static world-space cameras for comparing both sides of the gym.
constexpr LightShot approaches[]={
 {{-12,150,35},{-85,148,5.2f},33},
 {{-37,144,26},{-86,147,4.8f},38},
 {{-79,147,95},{-82,147,0},48},
 {{-45,153.27f,1.72f},{-105,153.27f,4},55},
 {{-44,126.5f,2.1f},{-64,132,5.7f},49},
 {{-50,161,2},{-68,166.8f,5},50},
 {{-46,151,7},{-67,148,5},61},
 {{-75,153.27f,1.72f},{-39,153.27f,3.62f},61},
 {{37.25f,120.5f,50},{37.25f,230,1},40},
 {{37.25f,165,1.73f},{37.25f,293,4.4f},57},
 {{37.25f,268,1.73f},{37.25f,172,4.8f},55},
 {{144.63f,145,26},{144.63f,214,0},40},
 {{144.63f,161,1.75f},{144.63f,241,1.4f},59},
 {{144.63f,242,1.73f},{144.63f,147,4},59},
 {{86,224,230},{86,225,0},59},
 {{37.25f,251,165},{39,251,0},69},
 {{144.63f,213,113},{146,213,0},55},
 {{97,194,68},{81,221,1},55},
 {{37.25f,316,37},{37.25f,199,0},42},
 {{127,143,58},{-45,149,5},27},
};
constexpr LightShot exteriorViews[]={
 {{-42.94f,178.91f,1.776f},{-64,153.1f,5.7f},52},
 {{-54.3f,154.79f,1.731f},{-61.11f,134.91f,4.267f},52},
 {{-53.6f,176.7f,1.738f},{-53.6f,121,3.1f},59},
 {{-52.55f,136.754f,1.698f},{-64.12f,142.879f,5.8f},63},
 {{-56.85f,166,1.73f},{-69,166.9f,5.236f},60},
 {{87.8f,244.5f,39.19f},{107,205.4f,1.38f},40.38f},
 {{143.61f,204.3f,2.715f},{92.4f,213.57f,2.61f},41},
 {{82.2f,273,131},{86,274,0},46},
 {{184,202,111},{0,421,2.8f},39},
 {{0,64,129},{-16,420,21},30},
 {{37.31f,245.47f,1.847f},{24,248.13f,4.13f},48},
 {{23.6f,205,1.78f},{-29.41f,204.81f,2.6f},54},
 {{55,188,1.662f},{68,207,3.11f},51},
 {{144.63f,105.74f,65},{144.63f,197.46f,2.278f},48},
 {{120,253,191},{100,248,0},60},
 {{99.1f,196,26},{96,301,1},45},
 {{8.983f,12.514f,1.671f},{11.913f,17.05f,1.465f},41.69f},
 {{12.378f,8.994f,1.684f},{8.659f,23.322f,3.12f},56},
 {{9.193f,38.32f,1.71f},{28,56,2.96f},49.25f},
 {{38,-17.51f,1.71f},{45.05f,-6.63f,1.96f},48.3f}
};
constexpr LightShot details[]={
 {{94.57f,172.9f,1.664f},{94.57f,183.99f,2.476f},50},
 {{82.7f,173.3f,2.088f},{74.7f,182,2.55f},50.77f},
 {{92.24f,182.015f,1.71f},{94.47f,180.383f,3.215f},61.4f},
 {{112.56f,140.41f,1.84f},{130.945f,119.91f,2.327f},48},
 {{27.92f,331.271f,120},{31,623,23.84f},31},
 {{-6.4f,698,313},{-.1f,151,2.311f},37},
 {{51.62f,167,99.91f},{-75.66f,152,0},37},
 {{-49.1f,174.17f,1.692f},{-75.63f,134.298f,6.629f},48}
};
// Ground-level return visits. Footing, fence openings and the view past
// each sign are easier to check from a former student's camera height.
constexpr LightShot streetViews[]={
 {{-22.5f,31.51f,1.675f},{-40.55f,52.1f,4.27f},51},
 {{-31.081f,44.614f,1.722f},{-35.62f,51.747f,1.966f},39},
 {{-1.81f,13.179f,1.72f},{0,0,1.668f},42},
 {{-8.63f,7.91f,1.794f},{2.23f,0,1.785f},48},
 {{22.87f,-1.43f,2.073f},{5.46f,45,6.626f},48},
 {{19.03f,1.904f,1.688f},{8,36.45f,5.1f},47},
 {{0,-17.23f,56},{0,-14,0},46},
 {{10,-34.61f,1.061f},{0,2.41f,3.216f},41.6f},
 {{43.76f,-15.84f,1.634f},{45.24f,-8.385f,1.729f},41},
 {{76.629f,104.17f,1.721f},{95.4f,89.33f,1.602f},44},
 {{76.32f,101.94f,1.093f},{77.87f,97.482f,.653f},40},
 {{93.3f,93.32f,1.602f},{118.73f,91.082f,1.446f},46},
 {{78.38f,187.022f,1.655f},{90.236f,223,1.91f},46},
 {{104.15f,182.331f,1.71f},{98.217f,234,2.43f},48.23f},
 {{35.918f,257.43f,1.67f},{37.16f,316.81f,2.65f},46},
 {{37.182f,285.58f,1.67f},{32.84f,239.47f,2.149f},46},
 {{48.12f,36.14f,1.71f},{48.31f,85.247f,3.02f},48.05f},
 {{46.65f,57.482f,1.722f},{42.41f,65.4f,2.98f},53.5f},
 {{-53.148f,-5.93f,1.677f},{-66.67f,-.28f,3.664f},46},
 {{-51.27f,4.69f,1.725f},{-71.343f,2.63f,4.899f},48},
 {{-148.27f,-8.53f,1.722f},{-118.f,-15.1f,6.274f},48},
 {{-60.32f,36.14f,1.74f},{-76.0f,35.12f,5.949f},48},
 {{-79.05f,-6.36f,1.669f},{-68.36f,-1.74f,3.822f},49},
 {{-58.08f,-1.721f,1.654f},{-63.061f,-5.381f,1.41f},44},
 {{-55.72f,.369f,1.774f},{-71.47f,.37f,4.054f},54},
 {{-143.86f,-16.75f,1.721f},{-153.16f,-7.32f,1.54f},50},
 {{-149.31f,8,1.721f},{-152,-18,1.982f},49},
 {{46.19f,61.38f,1.81f},{41.33f,66.087f,2.01f},48},
 {{101.08f,268.653f,1.74f},{51.23f,260.4f,3.588f},27},
 {{128.314f,277,45.86f},{62,270,1.529f},49},
 {{87.631f,249.82f,1.674f},{50.18f,263.818f,2.716f},34},
 {{42.891f,248.455f,1.683f},{24,248.15f,3.194f},41},
 {{-54.02f,180.16f,1.715f},{-67.72f,142.561f,6.523f},43},
 {{-139.55f,-2.01f,10.337f},{-164.78f,41.332f,1.779f},41}
};
void districtCheck(){
 V savedPosition=player.p;
 auto place=[](float x,float y,const wchar_t* title){
  player.p={x,y,.1f};
  check(wstring(hud::location())==title,"area name at outdoor landmark");
 };
 place(-62,130,L"二餐");
 place(-70,153,L"二餐与超市之间");
 place(-65,164,L"超市");
 place(-54,145,L"体育馆 · 西侧校道");
 place(37.25f,144,L"体育馆 · 东侧校道");
 place(37.25f,247,L"东院 · 看台后路");
 place(37.25f,318,L"北侧校道");
 place(144.63f,172,L"篮球场 · 公厕");
 place(144.63f,207,L"田径场");
 place(-65,.37f,L"西南教学楼");
 player.p=savedPosition;
 firstPerson=true;mode=Mode::Walk;hideHud=true;
 campusTime.set(582);
 for(int i=0;i<int(std::size(districtViews));i++){
  lightShot(districtViews[i]);screenshot(1101+i);
 }
 for(int i=0;i<int(std::size(approaches));i++){
  lightShot(approaches[i]);screenshot(1201+i);
 }
 for(int i=0;i<int(std::size(exteriorViews));i++){
  lightShot(exteriorViews[i]);screenshot(1241+i);
 }
 for(int i=0;i<int(std::size(details));i++){
  lightShot(details[i]);screenshot(1281+i);
 }
 for(int i=0;i<int(std::size(streetViews));i++){
  lightShot(streetViews[i]);screenshot(1301+i);
 }
 campusTime.set(1200);
 for(int i:{1,2,4,7,8,9,10,12,14,16,19,24,27,28,31,32}){
  lightShot(streetViews[i]);screenshot(1351+i);
 }
 for(int i:{0,1,4,7}){
  lightShot(details[i]);screenshot(1291+i);
 }
 for(int i:{0,1,4,5,8,10,11}){
  lightShot(exteriorViews[i]);screenshot(1261+i);
 }
 for(int i:{1,3,4,5,9,12,13,18}){
  lightShot(approaches[i]);screenshot(1221+i);
 }
 for(int i:{1,4,9,10,11,13,18,19}){
  lightShot(districtViews[i]);screenshot(1151+i);
 }
 check(glGetError()==GL_NO_ERROR,"district geometry views");
}

// Follow the visible return route in a single shot. Coordinates are measured
// along the walk. The angle is unwrapped so looking across to the shops does
// not cause a full turn. Times are relative to the start of the demonstration.
struct WestStep { float seconds,x,y,bearing; };
constexpr WestStep westWalk[]={
 { 0,-27.22f,204.79f,-90}, { 4,-33.68f,204.73f,-103},
 { 7,-37.41f,202.24f,-160}, {10,-37.71f,197.31f,-177},
 {15,-37.69f,188.94f,-170}, {20,-37.72f,180.97f,-183},
 {25,-38.23f,172.82f,-188}, {29,-38.36f,166.29f,-170},
 {33,-39.04f,159.82f,-159}, {35,-40.83f,157.12f,-139},
 {39,-46.35f,153.46f,-145}, {43,-50.58f,148.50f,-169},
 {47,-51.14f,141.97f,-183}, {53,-51.28f,132.09f,-178},
 {57,-51.58f,125.48f,-185}, {60,-51.61f,120.59f,-191}
};
LightShot westWalkView(float t){
 int i=0,last=int(std::size(westWalk))-1;
 while(i<last-1&&westWalk[i+1].seconds<t)i++;
 auto point=[](int j){
  auto& k=westWalk[j];
  return V{k.x,k.y,k.bearing};
 };
 int a=max(0,i-1),b=min(last,i+2);
 float dt=westWalk[i+1].seconds-westWalk[i].seconds;
 float u=sat((t-westWalk[i].seconds)/dt);
 V p=point(i),q=point(i+1);
 V m=(q-point(a))*(dt/(westWalk[i+1].seconds-westWalk[a].seconds));
 V n=(point(b)-p)*(dt/(westWalk[b].seconds-westWalk[i].seconds));
 V pose=mix(p,q,ease(u))+m*(u*sq(1-u))-n*(sq(u)*(1-u));
 float yaw=pose.z*(Pi/180);
 V eye=pose.xy()+up*(1.735f+.008f*sinf(10.42f*t));
 V aim=eye+face(yaw)*12+up*(.18f-.92f*ease(1-fabsf(t-33)/5.f));
 return {eye,aim,58.f};
}
void districtMovie(){
 ready=active=true;muted=true;firstPerson=true;hideHud=true;
 changeMode(Mode::Walk);helpLeft=noticeLeft=0;
 vector<u8> pixels(4*width*height);
 HANDLE stream=GetStdHandle(STD_OUTPUT_HANDLE);
 campusTime.set(582);
 V prior=westWalkView(0).eye;
 float drift=0,travel=0,maxStep=0;
 for(int i=0;i<3600;i++){
  float t=i/60.f;
  auto shot=westWalkView(t);
  V delta=(shot.eye-prior).xy();
  V ground=prior.xy()+up*terrain.floorZ(prior,.32f);
  drift=max(drift,(terrain.slide(ground,delta,.345f)-delta).len());
  travel+=delta.len();maxStep=max(maxStep,delta.len());
  campusTime.minute=582+t/60;
  player.clock+=1.f/60;
  lightShot(shot);
  sendFrame(pixels,stream);
  prior=shot.eye;
 }
 logline("West route %.2f metres, max step %.5f, collision drift %.6f",travel,maxStep,drift);
 check(travel>94&&travel<110&&maxStep<.04f&&drift<.0001f,"continuous one-minute west walk with real collisions");
 check(glGetError()==GL_NO_ERROR,"west walk frames");
 ready=active=false;
}
