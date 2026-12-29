#pragma once
#include "base.h"

// WinHTTP is confined to the connection workers. Rendering only moves bounded messages.
namespace online {
struct Invitation {
 wstring host;
 string secret;
 int port=0;
 bool local=false;
 bool valid()const{return port>0;}
 wstring encode()const{
  if(!valid())return {};
  return L"WG1 "+host+(local?L":"+std::to_wstring(port):L"")+L" "+wstring(secret.begin(),secret.end());
 }
 static Invitation parse(wstring src){
  while(!src.empty()&&iswspace(src.back()))src.pop_back();
  if(src.size()>128||src.substr(0,4)!=L"WG1 ")return {};
  size_t space=src.find(L' ',4);
  if(space==wstring::npos||src.size()!=space+25)return {};
  Invitation r;
  r.host=src.substr(4,space-4);
  for(wchar_t c:src.substr(space+1)){
   if(!((c>='a'&&c<='z')||(c>='A'&&c<='Z')||(c>='0'&&c<='9')||c=='_'||c=='-'))return {};
   r.secret+=char(c);
  }
  if(r.host.substr(0,10)==L"127.0.0.1:"){
   auto digits=r.host.substr(10);
   if(digits.empty()||digits.size()>5||digits.find_first_not_of(L"0123456789")!=wstring::npos)return {};
   r.port=_wtoi(digits.c_str());
   if(r.port<1024||r.port>65535)return {};
   r.host=L"127.0.0.1";r.local=true;
  }else{
   constexpr wchar_t suffix[]=L".trycloudflare.com";
   auto pos=r.host.find(L'.');
   if(pos==0||pos>63||r.host.substr(pos)!=suffix)return {};
   auto label=r.host.substr(0,pos);
   if(label.front()==L'-'||label.back()==L'-'||label.find_first_not_of(L"abcdefghijklmnopqrstuvwxyz0123456789-")!=wstring::npos)return {};
   r.port=443;
  }
  return r;
 }
};
struct LocalHost {
 Invitation here,publicLink;
 double nextRead=0;
 void discover(bool force=false){
  if(!force&&now()<nextRead)return;
  nextRead=now()+1.2;
  here={};publicLink={};
  wchar_t root[4096]={};
  auto n=GetEnvironmentVariableW(testing?L"WAIGAO_TEST_DIR":L"LOCALAPPDATA",root,4096);
  if(!n||n>=4096)return;
  wstring filePath=wstring(root)+(testing?L"\\room-v1.txt":L"\\Waigao\\room-v1.txt");
  HANDLE file=CreateFileW(filePath.c_str(),GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE|FILE_SHARE_DELETE,
                        nullptr,OPEN_EXISTING,FILE_ATTRIBUTE_NORMAL,nullptr);
  if(file==INVALID_HANDLE_VALUE)return;
  char data[1024];DWORD used=0;
  FILETIME stamp{},current{};GetSystemTimeAsFileTime(&current);
  bool ok=GetFileTime(file,nullptr,nullptr,&stamp)&&ReadFile(file,data,sizeof(data),&used,nullptr);
  CloseHandle(file);
  auto ticks=[](FILETIME t){return (uint64_t(t.dwHighDateTime)<<32)+t.dwLowDateTime;};
  if(!ok||used>=sizeof(data)||ticks(current)>ticks(stamp)+100000000ULL)return;
  wstring s(data,data+used);
  auto e=s.find('\n');if(e==wstring::npos)return;
  auto a=Invitation::parse(s.substr(0,e));
  if(!a.local)return;
  here=a;
  auto b=Invitation::parse(s.substr(e+1,s.find('\n',e+1)-e-1));
  if(b.valid()&&!b.local&&a.secret==b.secret)publicLink=b;
 }
} localHost;

string utf8(const wstring& w){
 if(w.empty())return {};
 int n=WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,w.data(),int(w.size()),nullptr,0,nullptr,nullptr);
 if(!n)return {};
 string v(n,0);WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,w.data(),int(w.size()),v.data(),n,nullptr,nullptr);
 return v;
}
wstring wide(const string& s){
 if(s.empty())return {};
 int n=MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,s.data(),int(s.size()),nullptr,0);
 if(!n)return {};
 wstring v(n,0);MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,s.data(),int(s.size()),v.data(),n);
 for(wchar_t c:v)if(c<32||c==127||(c>=0x2028&&c<=0x202e)||(c>=0x2066&&c<=0x2069))return {};
 return v;
}

struct Internet {
 HINTERNET value;
 explicit Internet(HINTERNET h):value(h){}
 ~Internet(){if(value)WinHttpCloseHandle(value);}
 Internet(const Internet&)=delete;
 Internet& operator=(const Internet&)=delete;
 operator HINTERNET()const{return value;}
};

struct Link {
 std::mutex guard;
 std::condition_variable wake;
 std::deque<string> incoming,outgoing;
 string pendingPose;
 std::atomic<bool> closing{false},finished{false};
 std::atomic<DWORD> code{0};

 void stop(){closing=true;wake.notify_all();}
 bool send(string packet){
  std::lock_guard<std::mutex> lock(guard);
  if(closing||outgoing.size()>=32)return false;
  if(packet[0]=='P')pendingPose=std::move(packet);
  else outgoing.push_back(std::move(packet));
  wake.notify_one();return true;
 }
 std::deque<string> read(){
  std::lock_guard<std::mutex> lock(guard);
  std::deque<string> result;result.swap(incoming);return result;
 }
 bool receive(HINTERNET ws){
  char buf[512];DWORD n=0;
  string packet;
  while(!closing){
   WINHTTP_WEB_SOCKET_BUFFER_TYPE type{};
   DWORD rc=WinHttpWebSocketReceive(ws,buf,sizeof(buf),&n,&type);
   if(rc!=NO_ERROR){code=rc;return false;}
   if(type!=WINHTTP_WEB_SOCKET_BINARY_MESSAGE_BUFFER_TYPE&&type!=WINHTTP_WEB_SOCKET_BINARY_FRAGMENT_BUFFER_TYPE)return false;
   if(packet.size()+n>512)return false;
   packet.append(buf,n);
   if(type==WINHTTP_WEB_SOCKET_BINARY_FRAGMENT_BUFFER_TYPE)continue;
   if(packet.empty())return false;
   std::lock_guard<std::mutex> lock(guard);
   if(incoming.size()>=256)return false;
   incoming.push_back(std::move(packet));packet.clear();
  }
  return true;
 }
 DWORD run(Invitation dest,string hello){
  Internet session(WinHttpOpen(L"Waigao/0.6",dest.local?WINHTTP_ACCESS_TYPE_NO_PROXY:WINHTTP_ACCESS_TYPE_AUTOMATIC_PROXY,
                               WINHTTP_NO_PROXY_NAME,WINHTTP_NO_PROXY_BYPASS,0));
  if(!session)return GetLastError();
  WinHttpSetTimeouts(session,4500,5000,5000,12000);
  Internet conn(WinHttpConnect(session,dest.host.c_str(),INTERNET_PORT(dest.port),0));
  if(!conn)return GetLastError();
  Internet request(WinHttpOpenRequest(conn,L"GET",L"/waigao/v1",nullptr,WINHTTP_NO_REFERER,WINHTTP_DEFAULT_ACCEPT_TYPES,
                                      dest.local?0:WINHTTP_FLAG_SECURE));
  if(!request)return GetLastError();
  DWORD disabled=WINHTTP_DISABLE_REDIRECTS|WINHTTP_DISABLE_COOKIES|WINHTTP_DISABLE_AUTHENTICATION;
  if(!WinHttpSetOption(request,WINHTTP_OPTION_DISABLE_FEATURE,&disabled,sizeof disabled)||
     !WinHttpSetOption(request,WINHTTP_OPTION_UPGRADE_TO_WEB_SOCKET,nullptr,0)||
     !WinHttpSendRequest(request,WINHTTP_NO_ADDITIONAL_HEADERS,0,WINHTTP_NO_REQUEST_DATA,0,0,0)||
     !WinHttpReceiveResponse(request,nullptr))return GetLastError();
  DWORD status=0,sz=sizeof status;
  if(!WinHttpQueryHeaders(request,WINHTTP_QUERY_STATUS_CODE|WINHTTP_QUERY_FLAG_NUMBER,nullptr,&status,&sz,nullptr))
   return GetLastError();
  if(status!=101)return status;
  Internet ws(WinHttpWebSocketCompleteUpgrade(request,0));
  if(!ws)return GetLastError();
  DWORD closeMs=1300;WinHttpSetOption(ws,WINHTTP_OPTION_WEB_SOCKET_CLOSE_TIMEOUT,&closeMs,sizeof closeMs);
  auto transmit=[&](string& msg){return WinHttpWebSocketSend(ws,WINHTTP_WEB_SOCKET_BINARY_MESSAGE_BUFFER_TYPE,msg.data(),DWORD(msg.size()));};
  if(closing)return 0;
  DWORD rc=transmit(hello);
  if(rc)return rc;
  std::thread reader([&](){receive(ws);stop();});
  while(!closing){
   string next;
   {
    std::unique_lock<std::mutex> lock(guard);
    wake.wait_for(lock,std::chrono::milliseconds(350),[&]{return closing||!pendingPose.empty()||!outgoing.empty();});
    if(closing)break;
    if(!outgoing.empty()){next=std::move(outgoing.front());outgoing.pop_front();}
    else next.swap(pendingPose);
   }
   if(!next.empty()&&(rc=transmit(next))!=NO_ERROR)break;
  }
  stop();
  WinHttpWebSocketClose(ws,WINHTTP_WEB_SOCKET_SUCCESS_CLOSE_STATUS,nullptr,0);
  reader.join();
  return rc;
 }
 static std::shared_ptr<Link> start(const Invitation& dest,int skin,const wstring& name){
  auto link=std::make_shared<Link>();
  string hello="WG01"+dest.secret+char(skin)+utf8(name);
  std::thread([link,dest,hello](){
   DWORD rc=link->run(dest,hello);
   if(rc)link->code=rc;
   link->stop();link->finished=true;
  }).detach();
  return link;
 }
};
}
