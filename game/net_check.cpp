// Optional transport integration test, only for an empty development room.
#include "online.h"
using namespace online;

int main(int argc,char** argv){
 testing=true;
 auto require=[](bool value,const char* msg){
  printf("%s %s\n",value?"PASS":"FAIL",msg);fflush(stdout);
  if(!value)ExitProcess(1);
 };
 localHost.discover(true);
 bool useInternet=argc==2&&string(argv[1])=="--public";
 auto mine=localHost.here,theirs=useInternet?localHost.publicLink:mine;
 require(mine.local&&theirs.valid()&&(!useInternet||!theirs.local),"read test room endpoints");
 require(!Invitation::parse(L"WG1 invalid 123").valid()&&!Invitation::parse(L"WG1 untrusted.invalid "+wstring(24,L'x')).valid(),"reject invalid endpoint");
 Room a,b,c;
 auto wait=[&](auto ok){
  double end=now()+16;
  while(now()<end){
   a.poll();b.poll();c.poll();
   if(ok())return true;
   Sleep(4);
  }
  printf("rooms %d %d %d; transport status %u %u %u\n",int(a.state),int(b.state),int(c.state),
    a.link?unsigned(a.link->code):0,b.link?unsigned(b.link->code):0,c.link?unsigned(c.link->code):0);
  return false;
 };
 player=Player{};player.p={1,20,.08f};
 a.join(mine,L"立德楼",1);
 require(wait([&]{return a.live();}),"native WinHTTP handshake");
 a.updatePlayer();
 b.join(theirs,L"小奶豆",4);
 require(wait([&]{return b.live()&&a.count()==2&&b.count()==2;}),"two native players");
 require(a.me!=b.me&&a.people[b.me].skin==4&&b.people[a.me].skin==1&&a.people[b.me].name==L"小奶豆","name and appearance");
 player.p={9,18,.04f};player.gait=.83f;player.facing=1.14f;
 firstPerson=false;b.updatePlayer();
 require(wait([&]{return b.people[a.me].visible&&a.people[b.me].visible;}),"initial positions in both directions");
 require(fabsf(a.people[b.me].pose.p.x-9)<.001f&&fabsf(b.people[a.me].pose.p.x-1)<.001f&&
         fabsf(a.people[b.me].pose.gait-.83f)<.01f,"correct remote pose");
 c.join(mine,L"小奶豆",0);
 require(wait([&]{return c.state==State::Lost;})&&c.error.find(L"名字")!=wstring::npos,"duplicate name rejected");
 c.leave();
 require(a.chat(L"西连廊见！")&&b.chat(L"我在二层"),"enqueue Unicode");
 auto got=[](Room& r,int id,const wstring& line){
  for(auto &m:r.history)if(m.id==id&&m.body==line)return true;
  return false;
 };
 require(wait([&]{return got(a,b.me,L"我在二层")&&got(b,a.me,L"西连廊见！");}),"bilingual chat round trip");
 require(wait([&]{return a.ping>=0&&b.ping>=0;}),"heartbeat RTT");
 printf("ping %d ms %d ms\n",a.ping,b.ping);
 auto worker=b.link;b.leave();
 require(wait([&]{return a.count()==1&&worker->finished;}),"leave and stop connection threads");
 c.join(theirs,L"小奶豆",3);
 require(wait([&]{return c.live()&&a.count()==2&&a.people[c.me].skin==3;}),"reuse disconnected name and change skin");
 auto ac=a.link,cc=c.link;
 a.leave();c.leave();
 require(wait([&]{return ac->finished&&cc->finished;}),"no transport workers remain");
}
