#pragma once
// Fixed ground and oblique views for the campus survey and geometry regressions.
constexpr LightShot districtViews[]={
 {{60.5f,252.1f,1.81f},{40,268.3f,2.81f},26},
 {{145,122,54},{-9,122,7.56f},31.35f},
 {{93,249,55},{4,248.8f,1.77f},35.7f},
 {{81,151,31.7f},{147,151,2.05f},33.71f},
 {{15,34.9f,25},{75,35.35f,10.25f},30.75f},
 {{-79.5f,74.38f,44.75f},{-116.88f,74.38f,12.11f},33.65f},
 {{-180,54.3f,39.5f},{-122,74.8f,10.13f},34.1f},
 {{196,111,72},{91,118,2},39.8f},
 {{-1.4f,219,141},{-1.4f,226.8f,0},36.31f},
 {{94.5f,260.4f,8.84f},{40,260.4f,2},33.5f},
 {{-0.7f,117.4f,1.72f},{0,100,4.5f},50.1f},
 {{56,167,9},{23,167,8},48},
 {{-45.43f,167,2.3f},{-33,167,4.75f},69},
 {{31,215,1.75f},{31,269,4},55},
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
 {{43.3f,265.5f,3.3f},{40.2f,281,3.3f},51},
 {{99,158,14},{149,168,1.9f},26},
 {{143.88f,160,1.86f},{147.32f,167.92f,2.51f},61},
 {{30.5f,283,1.75f},{30.5f,234,3.9f},56},
 {{46,209,30},{10,255,2},51},
 {{58.3f,96,17},{95.4f,103,0},42},
 {{88,254,7.2f},{40,261.2f,3.2f},27.55f},
 {{-1,128,8.2f},{0.25f,100.4f,8.1f},50.3f},
 {{-45.1f,166.9f,13},{-33,166.9f,8},72},
 {{47.26f,242,1.7f},{43.8f,255,2.35f},59},
 {{42.38f,245,3.4f},{43,274,2.8f},56},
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
void districtCheck(){
 firstPerson=true;mode=Mode::Walk;hideHud=true;
 campusTime.set(582);
 for(int i=0;i<int(std::size(districtViews));i++){
  lightShot(districtViews[i]);screenshot(1101+i);
 }
 campusTime.set(1200);
 for(int i:{1,4,9,10,11,13,18,19}){
  lightShot(districtViews[i]);screenshot(1151+i);
 }
 check(glGetError()==GL_NO_ERROR,"district geometry views");
}

void districtMovie(){
 ready=active=true;muted=true;firstPerson=true;hideHud=true;
 changeMode(Mode::Walk);helpLeft=noticeLeft=0;
 vector<u8> pixels(4*width*height);
 HANDLE stream=GetStdHandle(STD_OUTPUT_HANDLE);
 int count=0;
 auto cut=[&](int minute,LightShot start,LightShot end){
  constexpr int frames=180;
  campusTime.set(minute);
  for(int i=0;i<frames;i++){
   float t=float(i)/(frames-1);
   float u=.47f*t+.53f*ease(t);
   campusTime.minute=minute+.5*t;
   player.clock+=1.f/60;
   lightShot({mix(start.eye,end.eye,u),mix(start.aim,end.aim,u),mix(start.fov,end.fov,u)});
   sendFrame(pixels,stream);count++;
  }
  check(glGetError()==GL_NO_ERROR,"district travelling shot");
 };
 auto& view=districtViews;
 cut(551,{{94,244,8.81f},{39,258,2.1f},34},view[9]);
 cut(570,view[0],{{60.5f,262,1.81f},{40,266,2.92f},27});
 cut(582,{{98,262,59},{4,252,2},35.4f},view[2]);
 cut(591,view[8],{{-1.4f,197,119},{-1.4f,223,0},39});
 cut(596,view[1],{{126,129,46},{-1,125,7},33});
 cut(603,{{56,157,8},{23,165,8},48},view[11]);
 cut(624,{{-4,118,2.83f},{0,100,5.35f},52},view[10]);
 cut(687,view[3],{{85,156,28},{147,153,2},34});
 cut(708,view[14],{{143.66f,141,1.7f},{148.34f,157,2.1f},63});
 cut(725,view[7],{{178,118,64},{90,116,2},43});
 cut(736,view[18],{{108,110,1.71f},{76,104,3.4f},62});
 cut(758,view[4],{{31,35.17f,19},{75.3f,35.47f,8.02f},32});
 cut(818,view[5],{{-83,74.38f,34.23f},{-116.88f,74.38f,10.91f},34.17f});
 cut(851,view[6],{{-169,63.2f,36},{-122,74.8f,10.34f},36.25f});
 cut(926,view[42],{{-115.64f,76.49f,1.72f},{-94,76.49f,2.52f},58});
 cut(1199,{{93,268,7},{40,260.4f,2.6f},31},view[9]);
 check(count==2880,"48 seconds of the sports grounds and teaching wings");
 ready=active=false;
}
