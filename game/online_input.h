#pragma once
// Keep input ownership exclusive: either the world, a menu or a text field.
void lobby(Mode page){
 compose::message(L"");
 changeMode(page);
 if(page==Mode::Room){
  online::localHost.discover(true);
  hud::focus=online::localHost.here.valid()?0:1;
 }else if(page==Mode::Skin)hud::focus=compose::skin;
}
void returnTitle(){
 photo.close();online::room.leave();
 localSkin=0;firstPerson=true;snapNext=true;noticeLeft=0;
 compose::chat.clear();lobby(Mode::Entry);
}
void backSetup(){
 if(online::room.state==online::State::Joining){
  online::room.leave();lobby(Mode::Room);return;
 }
 if(mode==Mode::Room)lobby(Mode::Skin);
 else if(mode==Mode::Skin)lobby(Mode::Name);
 else if(mode==Mode::Name){lobby(Mode::Choice);hud::focus=1;}
 else returnTitle();
}
void connectTo(const online::Invitation& invite){
 if(!invite.valid()){compose::message(L"邀请格式不对，请重新复制完整邀请");return;}
 compose::message(L"");
 online::room.join(invite,compose::nickname.value,compose::skin);
}
void inviteFriend(){
 if(!online::room.live())return;
 auto current=online::room.address;
 if(current.local){
  online::localHost.discover(true);
  auto& pub=online::localHost.publicLink;
  if(!pub.valid()||current.secret!=pub.secret){
   compose::message(L"公网入口尚未就绪");return;
  }
  current=pub;
 }
 compose::message(compose::copy(window,current.encode())?L"邀请已复制，私发给朋友即可":L"复制失败，请再试一次");
}
void placeCaret(compose::Field& field,hud::Box box,int size){
 using namespace hud;
 float x=mouseX-box.x+max(0.f,measure(field.value.substr(0,field.caret),size)+unit-box.w);
 float previous=0;
 size_t at=0;
 while(at<field.value.size()){
  size_t after=compose::next(field.value,at);
  float width=measure(field.value.substr(0,after),size);
  if(x<(previous+width)*.5f)break;
  at=after;previous=width;
 }
 field.move(at,down[VK_SHIFT]);
}
void setupAction(int action){
 using namespace hud;
 if(action==SetupLayout{}.backId()){backSetup();return;}
 if(online::room.state==online::State::Joining||action<0)return;
 if(mode==Mode::Choice){
  if(!action){localSkin=0;startWalk();}
  else if(action==1)lobby(Mode::Name);
 }else if(mode==Mode::Name){
  auto& name=compose::nickname;
  if(!name.preedit.empty())return;
  if(action==nameField){placeCaret(name,SetupLayout{}.input(),lead);return;}
  name.value=compose::trim(name.value);name.move(name.value.size());
  if(name.value.empty()){compose::message(L"请先输入名字");return;}
  lobby(Mode::Skin);
 }else if(mode==Mode::Skin){
  if(action<characterCount)focus=compose::skin=action;
  else lobby(Mode::Room);
 }else if(mode==Mode::Room){
  if(action==0){
   online::localHost.discover(true);
   if(!online::localHost.here.valid()){compose::message(L"请先在本机启动外高服务器");return;}
   connectTo(online::localHost.here);
  }else{
   auto invite=online::Invitation::parse(compose::trim(compose::paste(window)));
   if(invite.local){compose::message(L"请使用房主复制的公网邀请");return;}
   connectTo(invite);
  }
 }
}
bool setupKey(int k){
 using namespace hud;
 if(!isSetup(mode))return false;
 if(k==VK_ESCAPE){backSetup();return true;}
 if(online::room.state==online::State::Joining)return true;
 if(k=='V'&&down[VK_CONTROL]&&mode==Mode::Room){setupAction(1);return true;}
 bool confirm=k==VK_RETURN||k==VK_SPACE;
 if(!confirm&&k!=VK_UP&&k!=VK_DOWN&&k!=VK_LEFT&&k!=VK_RIGHT&&k!=VK_TAB&&k!=VK_HOME&&k!=VK_END)return true;
 int dir=(k==VK_UP||k==VK_LEFT||(k==VK_TAB&&down[VK_SHIFT]))?-1:1;
 if(!keyboard&&hover>=0&&hover<2&&mode!=Mode::Skin)focus=hover;
 keyboard=true;hover=-1;
 if(mode==Mode::Skin){
  if(confirm)setupAction(characterCount);
  else setupAction(k==VK_HOME?0:k==VK_END?characterCount-1:(compose::skin+dir+characterCount)%characterCount);
 }else if(confirm)setupAction(focus);
 else focus=mode==Mode::Room&&!online::localHost.here.valid()?1:k==VK_HOME?0:k==VK_END?1:(focus+1)%2;
 return true;
}
void beginChat(){
 if(!online::room.live()||mode!=Mode::Walk||compose::typing)return;
 compose::typing=true;compose::scroll=0;pendingJump=false;
 memset(down,0,sizeof(down));lockPointer(false);syncEditor();
}
void endChat(bool send){
 auto& field=compose::chat;
 if(send){
  wstring msg=compose::trim(field.value);
  if(!msg.empty()&&!online::room.chat(msg)){
   online::room.note(L"发送失败，请稍后重试");return;
  }
 }
 field.clear();compose::scroll=0;compose::typing=false;
 memset(down,0,sizeof(down));syncEditor();lockPointer(true);
}
void scrollChat(int delta){
 compose::scroll=std::clamp(compose::scroll+delta,0,max(0,int(online::room.history.size())-1));
}
void editKey(int k,bool repeat){
 auto field=editField();if(!field||!field->preedit.empty())return;
 if(k==VK_ESCAPE||k==VK_RETURN){
  if(repeat)return;
  if(mode==Mode::Name){
   if(k==VK_ESCAPE)backSetup();else setupAction(0);
  }else endChat(k==VK_RETURN);
  return;
 }
 if(compose::typing&&(k==VK_PRIOR||k==VK_NEXT)){scrollChat(k==VK_PRIOR?4:-4);return;}
 if(mode==Mode::Name)compose::message(L"");
 field->key(window,k,down[VK_CONTROL],down[VK_SHIFT]);
}
void arrive(){
 localSkin=compose::skin;player.warp(0);
 // Two friends can see each other immediately. Further slots flank the centre aisle.
 int slot=online::room.me;
 if(slot>1){
  int pair=(slot-3)/2;
  float dx=slot==2?0.f:((slot%2)?-1.f:1.f)*(1.75f+(pair%3)*1.62f);
  float dy=slot==2?3.45f:3.9f+2.05f*(pair/3);
  player.p=player.p+right(player.yaw)*dx+face(player.yaw)*dy;
  player.renderZ=player.groundZ=player.p.z=terrain.floorZ(player.p,player.p.z+.3f,&player.surface);
  player.facing=player.yaw=std::remainder(player.yaw+Pi+atan2f(dx,dy),Tau);
 }
 firstPerson=true;hideHud=false;noticeLeft=0;snapNext=true;
 changeMode(active&&!minimized?Mode::Walk:Mode::Pause);
}
void pollOnline(){
 using namespace online;
 if(mode==Mode::Room&&room.state==State::Offline)localHost.discover();
 auto was=room.state;room.poll();
 if(room.state==State::Lost){
  auto reason=room.error;bool name=room.rename;
  room.leave();photo.close();localSkin=0;firstPerson=true;compose::chat.clear();
  lobby(name?Mode::Name:Mode::Room);compose::message(reason,6.);
  if(name){auto& f=compose::nickname;f.move(0);f.move(f.value.size(),true);}
 }else if(room.live()){
  if(was==State::Joining)arrive();
  room.updatePlayer();
 }
}
