#version 430
in vec3 vPos; flat in vec3 vNormal; flat in vec4 vColor;
uniform vec3 eye;
uniform vec3 sun;
uniform mat4 light;
uniform mat4 closer;
uniform sampler2DShadow depth;
uniform sampler2DShadow detail;
uniform sampler2D noiseTex;
out vec4 FragColor;
float noise(vec2 p){return textureLod(noiseTex,p/256.,0.).r;}
float fbm(vec2 p) {return noise(p)*.52+noise(p*2.03+.2)*.24+noise(p*4.19)*.16+noise(p*8.24)*.08;}
vec3 skyColor(vec3 dir){
 float z=max(0.,dir.z);
 float bright=pow(max(.001,dot(sun,dir)),12.);
 vec3 sky=mix(vec3(.92,.961,.984),vec3(.197,.545,.85),1.-exp(-4.7*z));
 sky=mix(sky,vec3(.95,.95,.93),bright*.77);
 vec2 uv=dir.xy/(.08+z)*vec2(2.1,3.7)+vec2(8.1,18.7);
 float clouds=fbm(uv)*.8+.2*fbm(uv*6.);
 sky=mix(sky,vec3(.985,.991,1.),smoothstep(.54,.743,clouds)*smoothstep(.0,.21,z)*.91);
 return sky;
}
#ifdef SKY
uniform mat3 ray;
in vec2 screen;
void main(){FragColor=vec4(skyColor(normalize(ray*vec3(screen,1))),1.);}
#else
float shadow(vec3 p,vec3 n){
 vec3 t=(closer*vec4(p+n*.032,1.)).xyz*.5+.5;
 if(max(abs(t.x-.5),abs(t.y-.5))<.498){
  t.z-=.000023;
  float s=0.;
  for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
   s+=texture(detail,t+vec3(vec2(i,j)*.00031,0.));
  return s/9.;
 }
 t=(light*vec4(p+n*.069,1.)).xyz*.5+.5;
 if(max(abs(t.x-.5),abs(t.y-.5))>.499)return 1.;
 t.z-=.000055;
 float s=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
  s+=texture(depth,t+vec3(vec2(i,j)*.000167,0.));
 return s/9.;
}
float grid(vec2 p,float w){
 vec2 wh=fwidth(p)+.00001;
 vec2 k=abs(fract(p+.5)-.5);
 vec2 m=(1.-smoothstep(vec2(w)-wh*.5,vec2(w)+wh*.5,k))*min(vec2(1.),2.*w/wh);
 return max(m.x,m.y);
}
void main(){
 vec3 P=vPos;
 vec3 dir=normalize(P-eye);
 vec3 N=normalize(vNormal);
 if(dot(N,dir)>0.)N=-N;
 float dist=length(eye-P);
 float diff=max(0.,dot(sun,N));
 int kind=int(vColor.a+.1);
 float lit=diff>0.?shadow(P,N):0.;
 vec3 base=vColor.rgb;
 vec2 q=abs(N.z)>.5?P.xy:vec2(abs(N.x)>.65?P.y:P.x,P.z);
 vec3 refl=reflect(dir,N);
 if(kind==1){
  float f=pow(1.-max(0.,dot(-dir,N)),3.);
  float strip=fbm(P.xy*.15);
  vec3 sk=skyColor(refl);
  base=mix(base*vec3(.72,.81,.88),sk*(.56+.34*strip),.30+smoothstep(-.1,1.,refl.z)*.38+f*.32);
  base*=.95+noise(floor(q*vec2(1.4,.23)))*.16;
  base+=.55*vec3(1.,.88,.7)*pow(max(.00001,dot(sun,refl)),53.);
 }else if(kind==2){
  base=mix(vec3(.19,.56,.63),vec3(.63,.83,.85),clamp(fbm(P.xy*vec2(.053,.68))+.45*refl.z-.45,0.,1.));
 }else if(kind==12){
  vec2 uv=vec2(P.x*.84+P.y*.6,P.z-.45*P.x);
  base*=.767+.393*fbm(uv*2.97)+.14*(noise(uv*26.39)-.5);
  base+=vec3(.041,.052,.006)*smoothstep(.87,1.,dot(-dir,sun));
 }else if(kind==3){
  base*=.78+.36*fbm(q*.52)+.124*(noise(q*31.)-.5);
 }else if(kind==4 || kind==8 || kind==5){
  base*=.977+.045*fbm(q*.48)+.034*(noise(q*45.)-.5);
  if(kind==4)base*=1.-.162*grid(q/vec2(2.45,1.45),.004);
  if(kind==8)base*=1.-.108*grid(q/vec2(1.49,1.5),.006);
 }else if(kind==9){
  vec2 st=q/vec2(.327,.112);
  vec2 wid=fwidth(st);
  st.x+=.5*mod(floor(st.y),2.);
  float bw=grid(st,.041);
  base=mix(base,base*1.56,bw*.68);
  base+=.041*(noise(floor(st))-.5)*(1.-smoothstep(.35,1.3,wid.y));
 }else if(kind==11){
  base*=1.-.091*grid(q/.155,.019)+.019*(noise(floor(q/.155))-.5);
 }else if(kind==10){
  base=mix(vec3(.823,.85,.842),skyColor(refl),.21);
  base+=vec3(.17,.16,.14)*pow(max(.001,dot(sun,refl)),16.);
 }else if(kind==7){
  vec2 st=q/vec2(.385,.129);
  float bw=grid(st,.035);
  base=mix(base,base*1.33,bw*.51);
  base+=.038*(noise(floor(st))-.5);
 }else if(kind!=6){
  if(base.g>base.b*1.21 && base.g>base.r*.89)
    base*=.855+.201*fbm(q*5.7)+.24*(noise(q*16.)-.48);
  else base*=.982+.026*fbm(q*.55);
 }
 float hemi=.53+.47*N.z;
 vec3 ambient=mix(vec3(.54,.55,.586),vec3(.748,.806,.881),hemi);
 vec3 key=vec3(.473,.415,.326)*lit*pow(diff,.68);
 vec3 c=base*(ambient+key);
 if(kind==1)c=base*(.86+lit*.23);
 if(kind==6)c=base*(.86+.26*abs(dot(N,sun)));
 if(kind==2)c=base;
 if(kind==12)c+=vec3(.044,.036,.002)*lit*(.41+.59*max(0.,N.z));
 float fog=1.-exp(-.00081*dist*pow(dist/350.,.41));
 c=mix(c,vec3(.631,.762,.846),min(.88,fog));
 FragColor=vec4(c,kind==10?.744:1.);
}
#endif

