
// Distant greenery gets an opaque, compact crown made from the bounds and
// colours of the imported plant. Keep full geometry for nearby plants and for
// collision, map generation and static shadow maps. Ground scatter never uses this.
struct PlantShape {
 vector<Vertex> vertices;
 static int8_t snorm(float v){return int8_t(roundf(std::clamp(v,-1.f,1.f)*127));}
 void tri(V a,V b,V c,V rgb,int kind){
  V n=cross(b-a,c-a).unit();
  for(V p:{a,b,c}){
   Vertex v{};v.p=p;v.nx=snorm(n.x);v.ny=snorm(n.y);v.nz=snorm(n.z);
   v.r=u8(min(255.f,rgb.x));v.g=u8(min(255.f,rgb.y));v.b=u8(min(255.f,rgb.z));v.kind=kind;
   vertices.push_back(v);
  }
 }
 void oval(V center,V extent,V rgb,int kind,int bands,int slices,float jitter=0){
  auto pt=[&](int k,int i){
   float a=Tau*(i+.37f*(k&1))/slices,b=Pi*(k/float(bands)-.5f);
   float r=cosf(b)*(1.f+jitter*sinf(a*2.78f+float(k))*.79f);
   return center+V{extent.x*r*cosf(a),extent.y*r*sinf(a),extent.z*sinf(b)};
  };
  for(int k=0;k<bands;k++)for(int i=0;i<slices;i++){
   int j=(i+1)%slices;
   V a=pt(k,i),b=pt(k,j),c=pt(k+1,j),d=pt(k+1,i);
   float t=.716f+.49f*(k+.5f)/float(bands)+.086f*sinf(3.7f*i+1.3f*k);
   if(k)tri(a,b,c,rgb*t,kind);
   if(k+1<bands)tri(a,c,d,rgb*(t+.034f),kind);
  }
 }
 bool build(const Vertex* data,int n,bool tree){
  V sum{},bottom{},top{};
  Bounds box;int cnt=0;
  for(int i=0;i<n;i++)if(data[i].kind==12){
    box.grow(data[i].p);sum+=V{float(data[i].r),float(data[i].g),float(data[i].b)};cnt++;
  }
  if(cnt<50)return false;
  V mid=(box.hi+box.lo)*.5f,r=(box.hi-box.lo)*.5f,rgb=sum/float(cnt);
  if(!tree){
   oval(mid,r*.96f,rgb,12,5,9,.052f);
   return true;
  }
  // Keep the actual taper and the colour of the principal trunk.
  float foot=std::max(.6f,mid.z-.24f*r.z);
  for(int i=0;i<n;i+=3){
   auto a=data[i],b=data[i+1],c=data[i+2];
   if(a.kind==12||std::min(a.p.z,std::min(b.p.z,c.p.z))>foot-.78f)continue;
   vertices.insert(vertices.end(),{a,b,c});
   if(vertices.size()>=165)break;
  }
  if(r.z>r.x*1.54f){
   for(int i=0;i<3;i++){
    V off{0,0,r.z*(-.49f+i*.49f)};
    float w=(1.f-i*.228f);
    oval(mid+off,{r.x*w,r.y*w,r.z*.49f},rgb*(.91f+.095f*i),12,4,7,.138f);
   }
  }else{
   oval(mid+V{0,0,.238f*r.z},{r.x*.703f,r.y*.72f,r.z*.753f},rgb*1.05f,12,5,8,.111f);
   for(int i=0;i<5;i++){
    float a=Tau*i*.2f;
    V off{.513f*r.x*cosf(a),.508f*r.y*sinf(a),r.z*(-.281f+.131f*sinf(1.36f*a))};
    oval(mid+off,{r.x*.473f,r.y*.487f,r.z*.586f},rgb*(.92f+.075f*cosf(a)),12,3,6,.161f);
   }
  }
  return vertices.size()<size_t(n)*.85f;
 }
};

