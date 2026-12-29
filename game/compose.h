#pragma once
#include "base.h"

namespace compose {
inline bool high(wchar_t c){return c>=0xd800&&c<=0xdbff;}
inline bool low(wchar_t c){return c>=0xdc00&&c<=0xdfff;}
size_t next(const wstring& s,size_t at){
 if(at>=s.size())return s.size();
 return at+1+(high(s[at])&&at+1<s.size()&&low(s[at+1]));
}
size_t prev(const wstring& s,size_t at){
 if(!at)return 0;
 return at-1-(at>1&&low(s[at-1])&&high(s[at-2]));
}
wstring trim(const wstring& input){
 auto a=input.find_first_not_of(L" \r\t\n　"),b=input.find_last_not_of(L" \r\t\n　");
 return a==wstring::npos?L"":input.substr(a,b-a+1);
}
wstring testClipboard;
bool copy(HWND owner,const wstring& s){
 if(testing){testClipboard=s;return !s.empty();}
 if(s.empty())return false;
 HGLOBAL data=GlobalAlloc(GMEM_MOVEABLE,(s.size()+1)*sizeof(wchar_t));if(!data)return false;
 auto p=GlobalLock(data);if(!p){GlobalFree(data);return false;}
 memcpy(p,s.c_str(),(s.size()+1)*sizeof(wchar_t));GlobalUnlock(data);
 bool ok=false;
 if(OpenClipboard(owner)){
  ok=EmptyClipboard()&&SetClipboardData(CF_UNICODETEXT,data);
  CloseClipboard();
 }
 if(!ok)GlobalFree(data);
 return ok;
}
wstring paste(HWND owner){
 if(testing)return testClipboard;
 wstring text;
 if(!OpenClipboard(owner))return text;
 auto data=GetClipboardData(CF_UNICODETEXT);
 if(data){
  auto p=static_cast<const wchar_t*>(GlobalLock(data));
  if(p){
   size_t cap=min<size_t>(512,GlobalSize(data)/sizeof(wchar_t));
   text.assign(p,wcsnlen(p,cap));GlobalUnlock(data);
  }
 }
 CloseClipboard();return text;
}

struct Field {
 size_t limit;
 wstring value,preedit;
 size_t caret=0,anchor=0;
 wchar_t pending=0;
 double blink=0;
 explicit Field(size_t cap):limit(cap){}
 size_t begin()const{return min(caret,anchor);}
 size_t end()const{return max(caret,anchor);}
 wstring selected()const{return value.substr(begin(),end()-begin());}
 void move(size_t at,bool extend=false){
  caret=min(at,value.size());if(!extend)anchor=caret;
  pending=0;blink=now();
 }
 void clear(){value.clear();preedit.clear();move(0);}
 void insert(const wstring& s){
  wstring add;
  for(size_t i=0;i<s.size()&&value.size()-(end()-begin())+add.size()<limit;){
   size_t j=next(s,i);wchar_t c=s[i];
   if(high(c)||low(c)){
    if(j-i==2&&value.size()-(end()-begin())+add.size()+2<=limit)add+=s.substr(i,2);
   }else if(c>=32&&c!=127&&!(c>=0x80&&c<0xa0)&&!(c>=0x200b&&c<=0x200f)&&
            !(c>=0x2028&&c<=0x202e)&&!(c>=0x2060&&c<=0x206f)&&c!=0xfeff)add+=c;
   i=j;
  }
  if(add.empty())return;
  size_t pos=begin();value.replace(pos,end()-pos,add);move(pos+add.size());
 }
 void character(wchar_t c){
  if(high(c)){pending=c;return;}
  if(low(c)&&pending)insert(wstring{pending,c});
  else if(!low(c)&&c>=32)insert(wstring(1,c));
  pending=0;
 }
 void remove(bool back){
  if(caret==anchor)anchor=back?prev(value,caret):next(value,caret);
  auto pos=begin();value.erase(pos,end()-pos);move(pos);
 }
 void key(HWND window,int k,bool ctrl,bool shift){
  if(ctrl&&k=='V'){
   auto contents=paste(window);
   // A recently copied invitation does not belong in a nickname or chat message.
   if(!online::Invitation::parse(trim(contents)).valid())insert(contents);
  }
  else if(ctrl&&k=='A'){move(0);move(value.size(),true);}
  else if(ctrl&&(k=='C'||k=='X')){
   if(copy(window,selected())&&k=='X')remove(true);
  }else if(k==VK_HOME)move(0,shift);
  else if(k==VK_END)move(value.size(),shift);
  else if(k==VK_LEFT)move(!shift&&caret!=anchor?begin():prev(value,caret),shift);
  else if(k==VK_RIGHT)move(!shift&&caret!=anchor?end():next(value,caret),shift);
  else if(k==VK_BACK||k==VK_DELETE)remove(k==VK_BACK);
 }
};
Field nickname(online::maxName),chat(online::maxChat);
bool typing=false;
int scroll=0;
POINT imeAt{};
int skin=0;
wstring feedback;
double feedbackUntil=0;
void message(const wstring& s,double length=3.5){
 feedback=s;feedbackUntil=now()+length;
}
wstring status(){return now()<feedbackUntil?feedback:L"";}
}
