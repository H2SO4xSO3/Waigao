#pragma once
// Included inside hud. Angles are clockwise from north in the map and compass.
struct Box{
 float x,y,w,h;
 float cx()const{return x+w*.5f;}
 float cy()const{return y+h*.5f;}
 float end()const{return x+w;}
 float bottom()const{return y+h;}
 bool contains(float mx,float my)const{return mx>=x&&mx<end()&&my>=y&&my<bottom();}
 Box grow(float v)const{return {x-v,y-v,w+2*v,h+2*v};}
};
void color(u32 c,float a=1){glColor4ub(c>>16,(c>>8)&255,c&255,u8(sat(a)*255));}
void vertex(V p){glVertex2f(p.x,p.y);}
void poly(std::initializer_list<V> pts,u32 c,float alpha=1){
 color(c,alpha);glBegin(GL_TRIANGLE_FAN);for(auto p:pts)vertex(p);glEnd();
}
void rect(Box b,u32 c,float a=1){
 poly({{b.x,b.y},{b.end(),b.y},{b.end(),b.bottom()},{b.x,b.bottom()}},c,a);
}
// Feather the outside by one framebuffer pixel even without default-framebuffer MSAA.
void rounded(Box b,float r,u32 c,float a=1){
 float aa=.55f/scale;
 r=min(r,min(b.w,b.h)*.5f);
 V outline[45],normal[45];
 int n=0;
 for(int k=0;k<4;k++){
  V center{k==0||k==3?b.end()-r:b.x+r,k<2?b.bottom()-r:b.y+r};
  for(int j=0;j<=10;j++){
   float t=.5f*Pi*(k+j*.1f);normal[n]={cosf(t),sinf(t)};
   outline[n]=center+normal[n]*max(0.f,r-aa);n++;
  }
 }
 outline[n]=outline[0];normal[n]=normal[0];
 color(c,a);glBegin(GL_TRIANGLE_FAN);vertex({b.cx(),b.cy()});
 for(int i=0;i<=n;i++)vertex(outline[i]);glEnd();
 glBegin(GL_QUAD_STRIP);
 for(int i=0;i<=n;i++){
  color(c,a);vertex(outline[i]);color(c,0);vertex(outline[i]+normal[i]*(2*aa));
 }
 glEnd();
}
void circle(float x,float y,float r,u32 c,float a=1){rounded({x-r,y-r,r*2,r*2},r,c,a);}
void line(V p,V q,u32 c,float thick=pen,float opacity=1){
 V d=q-p,n=V{-d.y,d.x}.unit();
 float aa=.5f/scale,k=max(0.f,thick*.5f-aa);
 opacity*=min(1.f,thick*scale);
 glBegin(GL_QUAD_STRIP);
 for(float v:{-k-aa*2,-k,k,k+aa*2}){
  color(c,abs(v)>k?0:opacity);
  vertex(p+n*v);vertex(q+n*v);
 }
 glEnd();
}
void path(std::initializer_list<V> pts,u32 c,float thick=pen,float alpha=1){
 auto i=pts.begin()+1;
 for(;i!=pts.end();i++)line(*(i-1),*i,c,thick,alpha);
}
void loop(float x,float y,float r,u32 c,float t=pen,float a=1){
 V p{x+r,y};
 for(int i=1;i<=48;i++){
  float u=Tau*i/48;
  V q{x+r*cosf(u),y+r*sinf(u)};line(p,q,c,t,a);p=q;
 }
}
void arrow(float x,float y,float dir,float r,u32 c,float a=1){
 V f{sinf(dir),-cosf(dir)},rt{cosf(dir),sinf(dir)},o{x,y};
 poly({o-f*(.24f*r),o+rt*(.74f*r)-f*(.68f*r),o+f*(1.12f*r),o-rt*(.74f*r)-f*(.68f*r)},c,a);
}
struct Label{GLuint id;float w,h;uint64_t last=0;};
uint64_t drawCount=0;
size_t glyphArea=0;
// Measuring a wrapping decision must never allocate a permanent texture.
HDC textMetrics(int px,bool heavy){
 static HDC canvas=CreateCompatibleDC(nullptr);
 static std::map<int,HFONT> fonts;
 auto& font=fonts[px*2+heavy];
 if(!font)font=CreateFontW(-px*2,0,0,0,heavy?strong:regular,FALSE,FALSE,FALSE,DEFAULT_CHARSET,
  OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,ANTIALIASED_QUALITY,DEFAULT_PITCH,sans);
 SelectObject(canvas,font);return canvas;
}
size_t wrapAt(const wstring& s,size_t from,int px,float width){
 SIZE size{};int fits=0;
 GetTextExtentExPointW(textMetrics(px,false),s.data()+from,int(s.size()-from),int(width*2),&fits,nullptr,&size);
 size_t at=from+max(0,fits);
 if(at<s.size()&&compose::low(s[at])&&at>from)at--;
 return at>from?at:compose::next(s,from);
}
float measure(const wstring& s,int px,bool heavy=false){
 if(s.empty())return 0;
 SIZE size{};GetTextExtentPoint32W(textMetrics(px,heavy),s.c_str(),int(s.size()),&size);
 return size.cx*.5f;
}
std::map<std::pair<wstring,int>,Label> cache;
Label raster(const wstring& str,int px,bool heavy,bool spaced=false){
 auto key=std::make_pair(str,px*4+heavy+2*spaced);
 auto it=cache.find(key);if(it!=cache.end()){it->second.last=++drawCount;return it->second;}
 // Chat and editable text would otherwise retain a texture for every keystroke.
 while(!cache.empty()&&(cache.size()>=640||glyphArea>1800000)){
  auto cold=std::min_element(cache.begin(),cache.end(),[](const auto& a,const auto& b){return a.second.last<b.second.last;});
  auto& l=cold->second;glyphArea-=size_t(l.w*l.h);
  glDeleteTextures(1,&l.id);cache.erase(cold);
 }
 HDC dc=CreateCompatibleDC(nullptr);
 HFONT font=CreateFontW(-px*2,0,0,0,heavy?strong:regular,FALSE,FALSE,FALSE,DEFAULT_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,
                        ANTIALIASED_QUALITY,DEFAULT_PITCH,spaced?startFont:sans);
 HGDIOBJ oldFont=SelectObject(dc,font);
 if(spaced)SetTextCharacterExtra(dc,int(startTracking*2));
 SIZE s{};GetTextExtentPoint32W(dc,str.c_str(),str.size(),&s);
 int w=s.cx+8,h=s.cy+8;
 BITMAPINFO b={};b.bmiHeader.biSize=sizeof(BITMAPINFOHEADER);b.bmiHeader.biWidth=w;b.bmiHeader.biHeight=-h;
 b.bmiHeader.biPlanes=1;b.bmiHeader.biBitCount=32;
 void* raw=nullptr;HBITMAP dib=CreateDIBSection(dc,&b,DIB_RGB_COLORS,&raw,nullptr,0);
 if(!raw)fail("Font rendering failed");
 HGDIOBJ old=SelectObject(dc,dib);
 memset(raw,0,w*h*4);SetTextColor(dc,RGB(255,255,255));SetBkColor(dc,0);
 TextOutW(dc,4,4,str.c_str(),str.size());
 GdiFlush();
 auto data=(u32*)raw;
 for(int i=0;i<w*h;++i)data[i]=0xFFFFFF|(data[i]<<24);
 Label l={texture(w,h,GL_RGBA8,GL_RGBA,data),w*.5f,h*.5f};
 glGenerateMipmap(GL_TEXTURE_2D);glTexParameterf(GL_TEXTURE_2D,GL_TEXTURE_LOD_BIAS,glyphBias);glTexParameteri(GL_TEXTURE_2D,GL_TEXTURE_MIN_FILTER,GL_LINEAR_MIPMAP_LINEAR);
 SelectObject(dc,old);DeleteObject(dib);SelectObject(dc,oldFont);DeleteObject(font);DeleteDC(dc);
 l.last=++drawCount;glyphArea+=size_t(l.w*l.h);cache.emplace(key,l);return l;
}
float text(const wstring& str,float x,float y,int size,u32 c=paper,bool bold=false,float align=0,float opacity=1,bool spaced=false){
 Label l=raster(str,size,bold,spaced);
 x=roundf((x-l.w*align)*scale)/scale;y=roundf((y-l.h*.5f)*scale)/scale;
 glEnable(GL_TEXTURE_2D);glBindTexture(GL_TEXTURE_2D,l.id);
 color(c,opacity);glBegin(GL_QUADS);
 glTexCoord2f(0,0);glVertex2f(x,y);glTexCoord2f(1,0);glVertex2f(x+l.w,y);
 glTexCoord2f(1,1);glVertex2f(x+l.w,y+l.h);glTexCoord2f(0,1);glVertex2f(x,y+l.h);
 glEnd();glDisable(GL_TEXTURE_2D);return l.w;
}

void key(const wstring& s,float x,float y,float w=keyWidth,bool dark=false,float a=1){
 Box b{x-w*.5f,y-keyHeight*.5f,w,keyHeight};
 rounded(b,rSmall,dark?white:keyEdge,dark?.35f*a:.86f*a);
 rounded(b.grow(-hair),rSmall-hair,dark?deep:paper,dark?.9f*a:a);
 text(s,x,y,tiny,dark?white:ink,true,.5f,a);
}
enum class Glyph {Play,Map,Tune,Book,Exit,Pin,Back,Forward,Reset,Close,Pause,Eye,Sound,Monitor,Key,Minus,Plus,Check,Person,Group,Copy,Home,Landscape,Sync,Chart,Hud,Clock,Mouse,Pencil};
void iconAt(Glyph g,float x,float y,float size,u32 c,float a=1){
 glPushMatrix();glTranslatef(x,y,0);glScalef(size/24,size/24,1);
 auto draw=[&](std::initializer_list<V> pts){path(pts,c,pen,a);};
 auto ringAt=[&](float x,float y,float r){loop(x,y,r,c,pen,a);};
 switch(g){
 case Glyph::Person:ringAt(0,-5,4);draw({{-8,9},{-8,6},{-5,3},{0,2},{5,3},{8,6},{8,9}});break;
 case Glyph::Group:ringAt(-3,-5,4);draw({{-11,9},{-11,6},{-8,3},{-3,2},{2,3},{5,6},{5,9}});
  draw({{4,-9},{7,-8},{8,-5},{7,-2},{4,-1}});draw({{6,2},{10,4},{11,8}});break;
 case Glyph::Copy:draw({{-5,-3},{10,-3},{10,10},{-5,10},{-5,-4}});draw({{-10,4},{-10,-9},{5,-9},{5,-6}});break;
 case Glyph::Home:draw({{-10,0},{0,-9},{10,0}});draw({{-7,-3},{-7,9},{7,9},{7,-3}});break;
 case Glyph::Play:poly({{-6,-10},{10,0},{-6,10}},c,a);break;
 case Glyph::Map:draw({{-10,-7},{-3,-10},{3,-7},{10,-10},{10,7},{3,10},{-3,7},{-10,10},{-10,-8}});draw({{-3,-10},{-3,7}});draw({{3,-7},{3,10}});break;
 case Glyph::Tune:for(int i:{-1,0,1}){float t=i*7.f,m=i?4.f:-4.f;draw({{-10,t},{m-2,t}});draw({{m+2,t},{10,t}});ringAt(m,t,2.3f);}break;
 case Glyph::Book:draw({{-10,-8},{-4,-8},{0,-6},{4,-8},{10,-8},{10,7},{4,7},{0,9},{-4,7},{-10,7},{-10,-9}});draw({{0,-6},{0,9}});break;
 case Glyph::Exit:draw({{1,-9},{-9,-9},{-9,9},{1,9}});draw({{-3,0},{10,0}});draw({{5,-5},{10,0},{5,5}});break;
 case Glyph::Pin:draw({{0,11},{-6.7f,2},{-8,-2},{-7,-6},{-4,-9},{0,-10},{4,-9},{7,-6},{8,-2},{6.7f,2},{0,11}});ringAt(0,-2,2.6f);break;
 case Glyph::Back:draw({{3,-7},{-4,0},{3,7}});break;
 case Glyph::Forward:draw({{-3,-7},{4,0},{-3,7}});break;
 case Glyph::Reset:draw({{-6,6},{-3,8},{2,8},{6,6},{8,2},{8,-2},{6,-6},{2,-8},{-2,-8},{-7,-4}});draw({{-8,-10},{-8,-3},{-1,-3}});break;
 case Glyph::Close:draw({{-6,-6},{6,6}});draw({{-6,6},{6,-6}});break;
 case Glyph::Pause:for(float x:{-6.f,2.f})rounded({x,-8,4,16},1,c,a);break;
 case Glyph::Eye:draw({{-11,0},{-5,-5},{0,-6},{5,-5},{11,0},{5,5},{0,6},{-5,5},{-11,0}});ringAt(0,0,2.5f);break;
 case Glyph::Sound:draw({{-10,-3},{-6,-3},{0,-8},{0,8},{-6,3},{-10,3},{-10,-4}});draw({{4,-4},{6,0},{4,4}});draw({{7,-7},{10,0},{7,7}});break;
 case Glyph::Landscape:draw({{-10,8},{-3,-6},{4,8},{-11,8}});draw({{1,2},{5,-3},{11,8},{4,8}});ringAt(6,-7,2);break;
 case Glyph::Sync:draw({{-9,-2},{-6,-6},{-2,-8},{2,-8},{6,-6},{9,-2},{9,-9}});draw({{9,-2},{2,-2}});
  draw({{9,2},{6,6},{2,8},{-2,8},{-6,6},{-9,2},{-9,9}});draw({{-9,2},{-2,2}});break;
 case Glyph::Chart:draw({{-10,-9},{-10,8},{11,8}});draw({{-7,3},{-2,-3},{3,0},{10,-8}});break;
 case Glyph::Hud:for(float i:{-1.f,1.f})for(float j:{-1.f,1.f})draw({{i*4,j*8},{i*10,j*8},{i*10,j*2}});
  ringAt(0,0,3);break;
 case Glyph::Pencil:draw({{-9,9},{-8,4},{5,-9},{9,-5},{-4,8},{-9,9}});draw({{2,-6},{6,-2}});break;
 case Glyph::Clock:ringAt(0,0,10);draw({{0,-6},{0,0},{5,3}});break;
 case Glyph::Mouse:draw({{-7,3},{-7,-3},{-6,-7},{-3,-10},{3,-10},{6,-7},{7,-3},{7,3},{6,7},{3,10},{-3,10},{-6,7},{-7,3}});
  draw({{0,-6},{0,-1}});break;
 case Glyph::Monitor:draw({{-10,-8},{10,-8},{10,5},{-10,5},{-10,-9}});draw({{0,5},{0,9}});draw({{-6,9},{6,9}});break;
 case Glyph::Key:draw({{-11,-7},{11,-7},{11,7},{-11,7},{-11,-8}});draw({{-5,3},{5,3}});for(int j=-1;j<=1;j++)draw({{j*5.f-1,-2},{j*5.f+1,-2}});break;
 case Glyph::Plus:draw({{0,-6},{0,6}});[[fallthrough]];
 case Glyph::Minus:draw({{-6,0},{6,0}});break;
 case Glyph::Check:draw({{-8,0},{-2,6},{8,-6}});break;
 }
 glPopMatrix();
}
void plane(float x,float y,float size,float angle=0){
 glPushMatrix();glTranslatef(x,y,0);glRotatef(angle,0,0,1);glScalef(size/64,size/64,1);
 poly({{-32,-5},{31,-24},{-8,5}},teal);
 poly({{-8,5},{31,-24},{-5,21}},deep);
 poly({{-5,21},{-1,9},{6,13}},water);
 poly({{-3,9},{31,-24},{18,20}},sea);
 line({-30,-5},{31,-24},teal,hair);line({18,20},{31,-24},sea,hair);
 glPopMatrix();
}

