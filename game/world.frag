#version 430
in vec3 vPos; in vec3 vNormal;
#ifdef FIGURE
in vec4 vColor;
in float bodyZ;
uniform int firstView;
#else
flat in vec4 vColor;
#endif
uniform vec3 eye;
uniform vec3 sun;
uniform mat4 light;
uniform mat4 closer;
uniform sampler2DShadow depth;
uniform sampler2DShadow detail;
uniform sampler2D noiseTex;
uniform mat4 avatarLight;
uniform sampler2DShadow avatarDepth;
uniform vec3 feet;
uniform float actorSpan;
uniform float opacity;
uniform float clockTime;
out vec4 FragColor;
float noise(vec2 p){return textureLod(noiseTex,p/256.,0.).r;}
float fbm(vec2 p) {return noise(p)*.52+noise(p*2.03+.2)*.24+noise(p*4.19)*.16+noise(p*8.24)*.08;}
vec3 skyColor(vec3 dir){
 float z=max(0.,dir.z);
 float bright=pow(max(.001,dot(sun,dir)),12.);
 vec3 sky=mix(vec3(.92,.961,.984),vec3(.167,.515,.831),1.-exp(-5.35*z));
 sky=mix(sky,vec3(.95,.95,.93),bright*.77);
 vec2 uv=dir.xy/(.08+z)*vec2(2.1,3.7)+vec2(8.1+.065*clockTime,18.7);
 float clouds=fbm(uv)*.8+.2*fbm(uv*6.);
 sky=mix(sky,vec3(.985,.991,1.),smoothstep(.54,.743,clouds)*smoothstep(.0,.21,z)*.91);
 return sky;
}
#ifdef SKY
uniform mat3 ray;
in vec2 screen;
void main(){FragColor=vec4(skyColor(normalize(ray*vec3(screen,1))),1.);}
#else
#ifndef FIGURE
layout(early_fragment_tests) in;
#endif
uniform int quality;
float sampleSun(sampler2DShadow tex,vec3 t,float px){
 if(quality<2){
  // Four hardware-filtered comparison taps cover both sides of a shadow edge.
  vec2 q=vec2(.73,.73)*px;
  return .25*(texture(tex,t+vec3(q,0.))+texture(tex,t-vec3(q,0.))+
      texture(tex,t+vec3(q.x,-q.y,0.))+texture(tex,t+vec3(-q.x,q.y,0.)));
 }
 float s=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
  s+=texture(tex,t+vec3(vec2(i,j)*px,0.));
 return s/9.;
}
float shadow(vec3 p,vec3 n){
 vec3 t=(closer*vec4(p+n*.030,1.)).xyz*.5+.5;
 float edge=max(abs(t.x-.5),abs(t.y-.5));
 float s=1.;
 if(edge>.432){
  vec3 q=(light*vec4(p+n*.096,1.)).xyz*.5+.5;
  q.z-=.000087;
  if(max(abs(q.x-.5),abs(q.y-.5))<.499)s=sampleSun(depth,q,.00013);
 }
 if(edge<.498){
  t.z-=.000042;
  s=mix(sampleSun(detail,t,.00035),s,smoothstep(.432,.498,edge));
 }
 if(distance(p,feet)<actorSpan){
  vec3 a=(avatarLight*vec4(p+n*.008,1.)).xyz*.5+.5;
  if(max(abs(a.x-.5),abs(a.y-.5))<.496){
   a.z-=actorSpan>10.?.000086:.000177;
   s=min(s,sampleSun(avatarDepth,a,actorSpan>10.?.0005:.0021));
  }
 }
 return s;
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
#ifdef FIGURE
 if(firstView!=0 && (bodyZ>1.386 || kind==16 || kind==17))discard;
 if(opacity<.999 && fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))>opacity)discard;
 float hemi=.5+.5*N.z;
 float difwrap=clamp((dot(sun,N)+.17)*.855,0.,1.);
 float lightness=firstView!=0?1.:shadow(P,N);
 float fres=pow(max(0.,1.-dot(N,-dir)),3.);
 vec3 color=vColor.rgb;
 vec3 highlight=reflect(dir,N);
 vec3 fill=mix(vec3(.695,.638,.55),vec3(.899,.88,.852),hemi);
 vec3 scatter=color*vec3(.192,.150,.108)*lightness*pow(difwrap,.68);
 vec3 value=color*fill+scatter+vec3(.047,.040,.021)*pow(max(.001,dot(sun,highlight)),12.)*lightness;
 value+=vec3(.041,.038,.029)*fres+.009*color;
 value.rg-=vec2(.06,.10)*max(vec2(0.),value.rg-.83);
 if(kind==16){
  float iridescence=pow(max(.001,dot(highlight,normalize(vec3(.31,-.28,.98)))),24.);
  float gloss=pow(max(.001,dot(sun,highlight)),94.)*lightness;
  value=color*(.825+.16*hemi+.18*difwrap*lightness);
  value+=vec3(.18,.258,.26)*iridescence+.25*gloss+vec3(.052,.079,.042)*fres;
 }
 if(kind==17)value=color*(.64+.32*lightness);
 FragColor=vec4(value,1.);
 return;
#else
 float lit=diff>0.?shadow(P,N):0.;
 vec3 base=vColor.rgb;
 vec2 q=abs(N.z)>.5?P.xy:vec2(abs(N.x)>.65?P.y:P.x,P.z);
 vec3 refl=reflect(dir,N);
 if(kind==15){
#ifdef FIGURE
  if(opacity<.999 && fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))>opacity)discard;
#endif
  float rim=pow(1.-clamp(dot(N,-dir),0.,1.),3.);
  base+=vec3(.079,.083,.104)*rim;
 }else if(kind==1){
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
  float fine=1.-smoothstep(6.,35.,dist);
  float fleck=noise(uv*28.39);
  base*=.818+.315*fbm(uv*3.7)+fine*(.26*(fleck-.5)+.135*(noise(uv*55.)-.5));
  base+=fine*vec3(.038,.048,.018)*smoothstep(.53,.92,fleck);
  base+=vec3(.041,.052,.006)*smoothstep(.87,1.,dot(-dir,sun));
 }else if(kind==13){
  vec2 stone=vec2(P.x+.79*P.y,P.z+.17*P.y);
  float detail=1.-smoothstep(8.,30.,dist);
  base*=.831+.289*fbm(stone*2.9)+detail*(.148*(noise(stone*13.)-.4)+.256*(noise(stone*87.)-.5));
  base+=vec3(.11,.093,.082)*detail*smoothstep(.66,.85,noise(stone*12.)*.72+.28*noise(stone*44.));
 }else if(kind==14){
  // Elliptical pebbles offset on alternate rows, band-limited at oblique angles.
  vec2 a=q*vec2(20.5,27.3);
  float aa=max(fwidth(a).x,fwidth(a).y);
  float vis=1.-smoothstep(.26,1.17,aa);
  base*=.868+.146*fbm(q*1.07);
  if(vis>.001){
   a.x+=.5*mod(floor(a.y),2.);
   float u=noise(floor(a)+.5);
   float d=length(fract(a)-.5+(u-.5)*.128);
   float joint=smoothstep(.384-.3*aa,.486+.3*aa,d);
   float fleck=smoothstep(.694,.76,u);
   base*=mix(1.,(1.12-.38*joint-.086*d+.292*(u-.41))*
         (1.-fleck*(base.r>.76?.165:.427)),vis);
  }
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
 if(kind!=15 && abs(P.z-feet.z)<.33){
  float contact=exp(-dot(P.xy-feet.xy,P.xy-feet.xy)*9.-abs(P.z-feet.z)*10.);
  c*=1.-.35*contact;
 }
 if(kind==1)c=base*(.86+lit*.23);
 if(kind==6)c=base*(.86+.26*abs(dot(N,sun)));
 if(kind==2)c=base;
 if(kind==12){
  c=mix(c,base*vec3(.862,.888,.882),.23);
  c+=vec3(.032,.031,.002)*lit*(.41+.59*max(0.,N.z));
 }
 float fog=1.-exp(-.00081*dist*pow(dist/350.,.41));
 c=mix(c,vec3(.631,.762,.846),min(.88,fog));
 FragColor=vec4(c,kind==10?.744:1.);
#endif
}
#endif



