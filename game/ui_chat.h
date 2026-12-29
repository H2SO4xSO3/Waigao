#pragma once
// DDNet-inspired rolling text: coloured names, inline portraits and only the current lines.
Box chatField(){
 float width=min(typingWidth,W*chatWidthRatio);
 float bottom=H-edge-2*hudMapR-chatTail-small;
 return {edge,bottom-chatBoxH,width,chatBoxH};
}
void chatLog(){
 if(!online::room.live())return;
 auto& history=online::room.history;
 auto box=chatField();
 bool focused=compose::typing;
 float y=box.bottom();
 if(focused){
  rounded(box,rMid,chatGround,.93f);
  text(L"房间",box.x+chatPad,box.cy(),chatSize,yellow,true);
  float x=box.x+sectionGap;
  rect({x-small,box.y+chatPad,hair,box.h-2*chatPad},white,.3f);
  editBox(compose::chat,{x,box.y,box.w-sectionGap-chatPad,box.h},L"输入消息，回车发送",chatSize,true);
  y=box.y-small;
  if(compose::scroll>0){
   text(L"↓",box.end()-group,box.cy(),label,mint,true,.5f);
  }
 }
 size_t skip=focused?size_t(compose::scroll):0;
 if(skip&&skip>=history.size())skip=history.empty()?0:history.size()-1;
 int lines=focused?max(1,int((y-edge)/chatRow)):5;
 double t=now();
 for(size_t j=skip;j<history.size()&&lines;j++){
  const auto& line=history[history.size()-1-j];
  float alpha=focused?1.f:ease(float(line.time+chatTime-t)/chatFade);
  if(alpha<=0)break;
  bool playerLine=line.id>0;
  wstring by=playerLine?line.name+L"  ":L"";
  float leadWidth=playerLine?measure(by,chatSize,true)+chatLine:small;
  float wrap=min(chatWrap,box.w-2*chatPad);
  vector<wstring> chunks;
  size_t a=0;
  while(a<line.body.size()){
   float available=wrap-(chunks.empty()?leadWidth:chatLine);
   size_t b=wrapAt(line.body,a,chatSize,available);
   chunks.push_back(line.body.substr(a,b-a));a=b;
  }
  if(chunks.empty())continue;
  int first=max(0,int(chunks.size())-lines);
  int shown=int(chunks.size())-first;
  float top=y-shown*chatLine-unit;
  if(top<small)break;
  float widest=0;
  for(int i=first;i<int(chunks.size());i++)
   widest=max(widest,measure(chunks[i],chatSize)+(i?chatLine:leadWidth));
  rounded({box.x,top,widest+2*chatPad,y-top},rSmall,chatGround,(focused?.88f:.72f)*alpha);
  for(int i=first;i<int(chunks.size());i++){
   float cy=top+pen+(i-first+.5f)*chatLine;
   float x=box.x+chatPad;
   if(i==0&&playerLine){
    portrait(line.skin,x+related-hair,cy,related-hair,accent(line.id),alpha);
    text(by,x+chatLine,cy,chatSize,accent(line.id),true,0,alpha);
   }
   text(chunks[i],x+(i==0?leadWidth:chatLine),cy,chatSize,playerLine?chatInk:chatNote,false,0,alpha);
  }
  y=top-unit;lines-=shown;
 }
}
