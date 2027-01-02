#version 430
in vec3 vPos; in vec3 vNormal;
#ifdef FIGURE
in vec4 vColor;
in float bodyZ;
uniform int firstView;
#else
flat in vec4 vColor;
flat in float pane;
in vec2 leafUV;
#endif
uniform vec3 eye;
uniform vec3 sun;
uniform vec3 solar;
uniform vec3 ambientTint,keyTint,horizon,zenith;
uniform vec3 phase; // daylight, electric lights, warm twilight
uniform sampler2D campusLights;
uniform sampler2D canopyMap;
uniform vec3 canopyDomain;
uniform sampler2DArray materials;
uniform mat4 plazaLight;
uniform sampler2DShadow plazaDepth;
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
out vec4 FragColor;
float noise(vec2 p){return textureLod(noiseTex,p/256.,0.).r;}
float fbm(vec2 p) {return noise(p)*.52+noise(p*2.03+.2)*.24+noise(p*4.19)*.16+noise(p*8.24)*.08;}
uniform sampler2D skyA,skyB,cloudShade;
uniform vec3 cloudKeys;
// The optical dome is centred on the grounds. Intersect a representative
// altitude for the small parallax and wind shift between the two integrations.
vec2 domeUV(vec3 dir,vec3 origin,float age){
 vec3 eyeOffset=origin-vec3(0.,150.,0.)-vec3(8.533333,4.266667,0.)*age;
 vec3 ray=dir+eyeOffset*(max(dir.z,0.)/1530.);
 return .5+.5*ray.xy/max(.001,length(ray)+ray.z);
}
vec4 optical(sampler2D tex,vec2 uv){
#ifdef SKY
 // Sub-pixel optical-depth filtering for the stratified ray samples. Only
 // cloud light is filtered, so stars, façades and the solar disc stay sharp.
 float r=.623/float(textureSize(tex,0).x);
 vec2 u=vec2(r,.46*r),v=vec2(u.y,-r);
 return .25*(textureLod(tex,uv+u,0.)+textureLod(tex,uv-u,0.)+
             textureLod(tex,uv+v,0.)+textureLod(tex,uv-v,0.));
#else
 return textureLod(tex,uv,0.);
#endif
}
vec4 cloudLayer(vec3 dir,vec3 origin){
 if(dir.z<.036)return vec4(0.,0.,0.,1.);
 vec4 a=optical(skyA,domeUV(dir,origin,cloudKeys.x));
 if(cloudKeys.z<.0001)return a;
 vec4 b=optical(skyB,domeUV(dir,origin,cloudKeys.y));
 return mix(a,b,cloudKeys.z);
}
float cloudSun(vec3 p){
 vec2 xy=p.xy-sun.xy*(p.z/max(sun.z,.06));
 vec2 uv=(xy-vec2(0.,150.))/680.;
 float v=textureLod(cloudShade,.5+uv,0.).r;
 float edge=max(abs(uv.x),abs(uv.y));
 return mix(.358+.642*v,1.,smoothstep(.42,.50,edge));
}
vec3 clearSky(vec3 dir){
 float z=max(0.,dir.z);
 float alignment=dot(dir,solar);
 float day=phase.x, night=phase.y, dusk=phase.z;
 float towards=pow(max(.0,alignment),5.);
 vec3 upper=mix(zenith,vec3(.161,.367,.582),day*(1.-dusk));
 vec3 sky=mix(horizon,upper,1.-exp(-3.48*z));
 // A longer optical path near the horizon mutes the blue of the zenith.
 float rayleigh=alignment*alignment;
 sky+=vec3(.046,.041,.036)*rayleigh*day*(1.-dusk);
 sky+=vec3(.024,.01,-.021)*day*(1.-dusk)*exp(-2.37*z);
 // A warmer band on the solar side, cooler violet in the opposing sky.
 sky+=dusk*vec3(.444,.208,.049)*towards*exp(-3.2*z);
 sky+=day*vec3(.182,.163,.134)*towards;
 // Soft skyglow towards the city. Lower the contrast of low-altitude stars.
 sky*=mix(vec3(1.),vec3(.86,.731,.595),night);
 sky+=night*vec3(.165,.107,.066)*exp(-3.34*z)*(.58+.42*dir.y);
 float solarDistance=length(dir-solar),lunarDistance=length(dir+solar);
 float nearSun=smoothstep(-.061,.056,solar.z);
 sky+=mix(vec3(1.,.365,.102),vec3(1.,.877,.604),day)*
      (.371*exp(-solarDistance*5.91)+.89*exp(-solarDistance*34.))*nearSun;
 sky+=vec3(1.,.892,.649)*(1.-smoothstep(.008,.0095,solarDistance))*2.72*nearSun;
 if(night>.01&&z>.013){
  vec2 st=dir.xy/(1.+z)*287.;
  float h=noise(floor(st)+.5);
  vec2 offset=vec2(fract(h*91.7),fract(h*387.1));
  float spark=length(fract(st)-.17-offset*.66);
  float twinkle=smoothstep(.989,1.,h)*(1.-smoothstep(.038,.227,spark));
  sky+=vec3(.852,.925,1.)*twinkle*.491*smoothstep(.112,.518,z)*night;
  vec3 blue=vec3(.669,.806,1.);
  sky+=blue*(.19*exp(-lunarDistance*17.)+.064*exp(-lunarDistance*63.))*night;
  if(lunarDistance<.016){
   // Anchor the lunar surface to the disc as it travels across the sky.
   vec3 right=normalize(cross(vec3(0.,0.,1.),solar));
   vec2 uv=vec2(dot(dir,right),dot(dir,cross(right,solar)))/.014;
   float relief=sqrt(max(0.,1.-dot(uv,uv)));
   float maria=smoothstep(.38,.63,fbm(uv*2.29+vec2(63.1,81.7)));
   float rock=mix(.63,.92,maria)*(.82+.18*relief);
   vec3 moon=mix(vec3(1.,.752,.593),vec3(.911,.961,1.),smoothstep(.02,.24,-solar.z));
   sky+=moon*(1.-smoothstep(.0126,.0156,lunarDistance))*rock*night;
  }
 }
 float nearHorizon=exp(-4.85*z)*dusk;
 sky=mix(sky,vec3(1.13,.918,.671),.35*towards*nearSun*nearHorizon);
 return sky;
}
vec3 compositeSky(vec3 dir,vec4 layer){
 vec3 bg=clearSky(dir);
 return sqrt(max(vec3(0.),bg*bg*layer.a+layer.rgb));
}
#ifdef SKY
uniform mat3 ray;
in vec2 screen;
void main(){
 vec3 dir=normalize(ray*vec3(screen,1));
 vec4 layer=cloudLayer(dir,eye);
 FragColor=vec4(compositeSky(dir,layer),layer.a);
}
#else
vec3 skyColor(vec3 dir){return compositeSky(dir,cloudLayer(dir,vPos));}
#if !defined(FIGURE) && !defined(CUTOUT)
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
// Night luminaires use the same attenuation on surfaces and characters.
vec3 localLights(vec3 p,vec3 n){
 if(phase.y<.001)return vec3(0.);
 ivec2 tile=ivec2(floor((p.xy+vec2(192.,84.))/6.));
 if(any(lessThan(tile,ivec2(0)))||any(greaterThanEqual(tile,ivec2(64,80))))return vec3(0.);
 int row=tile.x+64*tile.y;
 int count=int(texelFetch(campusLights,ivec2(0,row),0).x);
 vec3 lightSum=vec3(0.);
 for(int i=0;i<count;i++){
  vec4 src=texelFetch(campusLights,ivec2(2*i+1,row),0);
  vec3 toLight=src.xyz-p;
  float r2=dot(toLight,toLight);
  float u=r2/(src.w*src.w);
  if(u>=1.)continue;
  vec4 lightColor=texelFetch(campusLights,ivec2(2*i+2,row),0);
  vec3 aim=toLight*inversesqrt(max(.001,r2));
  float falloff=(1.-u)*(1.-u)/(1.+5.3*u);
  float cone=lightColor.w==0.?1.:smoothstep(-.15,.41,-lightColor.w*aim.z);
  lightSum+=lightColor.rgb*(.17+.83*max(0.,dot(n,aim)))*falloff*cone;
 }
 // The gate casts a grazing, warm pool across the forecourt; the depth tile
 // picks up the actual sphere pedestals, railings and parked vehicles.
 vec2 court=abs(p.xy-vec2(0.,-13.));
 float strength=(1.-smoothstep(12.,25.,court.x))*(1.-smoothstep(13.,19.,court.y));
 strength*=1.-smoothstep(1.,6.,p.z);
 if(strength>.001){
  vec3 coord=(plazaLight*vec4(p+n*.081,1.)).xyz*.5+.5;
  coord.z-=.00029;
  float visible=sampleSun(plazaDepth,coord,1./1536.);
  float lambert=max(0.,dot(n,normalize(vec3(-.654,.827,.273))));
  lightSum+=vec3(1.,.906,.755)*strength*visible*pow(lambert,.64)*1.298;
  lightSum+=vec3(.105,.098,.067)*strength;
  lightSum+=vec3(.091,.072,.053)*strength*max(0.,-n.y);
 }
 // Indirect spill from the lit apron reaches the road without turning
 // its surface blue-black between the pools of the roadside fixtures.
 if(p.y<0.&&p.z<1.5)lightSum+=vec3(.104,.087,.048)*smoothstep(23.,34.,-p.y)*(1.-smoothstep(19.,57.,court.x))*
   (1.-smoothstep(14.,37.,court.y))*max(n.z,0.);
 return lightSum*phase.y;
}
float grid(vec2 p,float w){
 vec2 wh=fwidth(p)+.00001;
 vec2 k=abs(fract(p+.5)-.5);
 vec2 m=(1.-smoothstep(vec2(w)-wh*.5,vec2(w)+wh*.5,k))*min(vec2(1.),2.*w/wh);
 return max(m.x,m.y);
}
// Trace a shallow box seen through the front glass. The virtual ceiling,
// pillars and rear doors move with the view. They are facade details only.
vec3 lobby(vec3 p,vec3 ray){
 // Mirror the rear lobby into the same room coordinates as the south glazing.
 if(p.y>95.){p=vec3(p.x,172.65-p.y,p.z+.557);ray.y=-ray.y;}
 bool upper=p.z>5.;
 float top=upper?7.56:4.464;
 float bottom=upper?5.523:1.125;
 vec3 d=vec3(ray.x,max(.03,ray.y),ray.z);
 vec3 wall=vec3(d.x<0.?-6.97:6.97,77.12,d.z<0.?bottom:top);
 vec3 t=abs(wall-p)/max(abs(d),vec3(.0001));
 vec3 hit=p+min(t.x,min(t.y,t.z))*d;
 vec3 tint=vec3(1.,.862,.618);
 float night=phase.y;
 vec3 finish=vec3(.62,.625,.578);
 if(t.z<min(t.x,t.y)){
  vec2 tile=hit.xy/vec2(1.48,1.29);
  if(d.z>0.){
   vec2 f=abs(fract(tile)-.5);
   float strip=1.-smoothstep(.082,.127,f.y);
   float lamp=strip*(1.-smoothstep(.293,.332,f.x));
   float beam=smoothstep(.423,.455,f.x);
   finish=tint*(.698-.307*beam-.132*grid(tile,.019)+lamp*(.784+night*.264));
  }else{
   finish=vec3(.408,.394,.343)*(.983-.273*grid(hit.xy/.736,.013));
   finish+=tint*.125*smoothstep(.08,.26,abs(sin(hit.x*1.054)));
  }
 }else if(t.x<t.y){
  float frame=smoothstep(.378,.402,abs(fract(hit.y*.583)-.5));
  finish=mix(vec3(.625,.513,.329),vec3(.198,.176,.151),frame);
 }else{
  float column=smoothstep(.438,.459,abs(fract(hit.x/3.01+.5)-.5));
  vec2 bay=vec2(hit.x/1.004,(hit.z-bottom)/1.985);
  finish=mix(vec3(.237,.237,.195),vec3(.596,.538,.406),smoothstep(1.66,2.08,hit.z-bottom));
  finish*=1.-.57*grid(bay,.022);
  finish=mix(finish,vec3(.668,.531,.319),column);
 }
 float beam=smoothstep(.454,.47,abs(fract((p.x+d.x*(74.69-p.y)/d.y)/3.326)-.5));
 return mix(finish,vec3(.279,.223,.172),beam*.71)*(.861+.139*night);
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
 float lightness=(firstView!=0?1.:shadow(P,N))*cloudSun(P)*smoothstep(.012,.158,abs(solar.z));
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
 vec3 portrait=mix(vec3(.50,.543,.727),vec3(1.),phase.x);
 value*=mix(portrait,vec3(1.,.846,.747),phase.z*.52);
 value+=color*min(localLights(P,N)*.49,vec3(.51));
 FragColor=vec4(value,1.);
 return;
#else
 vec3 base=vColor.rgb;
 vec2 q=abs(N.z)>.5?P.xy:vec2(abs(N.x)>.65?P.y:P.x,P.z);
 float materialShine=0.;
 vec3 geomN=N;
 if(kind==3 || kind==4 || kind==5 || kind==8 || kind==27 || kind==28 ||
    kind==11 || kind==7 || kind==9 || kind==23 || kind==30 || kind==31 || kind==35 || kind==36 || kind==38){
  bool grass=kind==3||kind==31,stone=kind==8,road=kind==5||kind==30,steps=kind==28;
  float layer=grass?4.:stone?3.:steps?2.:road?0.:1.;
  float scale=kind==30?1.637:grass?3.15:stone?4.5:steps?2.4:road?3.4:3.8;
  vec2 uv=q/scale;
  vec4 tile=texture(materials,vec3(uv,layer));
  float albedo=tile.r;
  if(grass || road || layer==1.){
   vec2 big=mat2(.791,.611,-.611,.791)*uv*.368+.4;
   albedo=mix(albedo,texture(materials,vec3(big,layer)).r,.32);
  }
  float intensity=grass?1.69:stone?1.29:road?1.51:steps?1.132:1.66;
  base*=max(.24,1.+intensity*(albedo-.5));
  vec2 slope=(tile.gb*2.-1.)*(grass?.765:layer==1.?.44:.85);
  vec3 tangent=abs(N.z)>.5?vec3(1.,0.,0.):abs(N.x)>.65?vec3(0.,1.,0.):vec3(1.,0.,0.);
  vec3 bitangent=abs(N.z)>.5?vec3(0.,1.,0.):vec3(0.,0.,1.);
  N=normalize(N+slope.x*tangent+slope.y*bitangent);
  materialShine=(1.-tile.a)*.218+(steps?.099:road?.035:.016);
 }
#ifdef CUTOUT
 if(kind==26){
  vec4 sprig=texture(materials,vec3(leafUV,5.));
  float lod=smoothstep(10.,58.,dist);
  if(sprig.a<mix(.395,.121,lod))discard;
  base=mix(sprig.rgb*vec3(.78,.881,1.014),vec3(.216,.29,.243),.573);
  N=normalize(N*.28+vec3(0.,0.,.431));
  kind=12;
 }else if(kind==29){
  // A clipped hedge has a solid core under the individual leaf tips.
  vec2 plane=vec2(P.x+.171*P.y,P.z+.875*P.y);
  vec4 leaf=texture(materials,vec3(plane*.724,6.));
  vec4 second=texture(materials,vec3(mat2(.751,.661,-.661,.751)*plane*.893,6.));
  leaf=mix(second,leaf,leaf.a*.86);
  float cluster=fbm(plane*2.32);
  base=mix(base,vec3(.324,.356,.219),.369)*(.571+.594*leaf.b+.238*cluster);
  N=normalize(N*.51+vec3(leaf.rg-.5,.435));
  float sheen=smoothstep(.728,.966,leaf.b)*smoothstep(.642,.944,cluster);
  base+=vec3(.166,.166,.151)*sheen;
  materialShine=.143;kind=12;
 }else if(kind==12){
  // Project the leaf tile onto two oblique axes. The second axis prevents
  // grazing faces from turning into streaks. Keep the mip average at distance.
  float clip=1.-smoothstep(29.,146.,dist);
  vec2 uv=vec2(.817*P.x+.58*P.y+.167*P.z,.852*P.z+.414*P.x-.551*P.y);
  vec2 uv2=vec2(.471*P.x-.852*P.y-.144*P.z,.813*P.z-.494*P.y);
  vec4 sprig=texture(materials,vec3(uv*.508,6.));
  vec4 detail=texture(materials,vec3(uv2*.633,6.));
  float grazing=1.-clamp(dot(-dir,N),0.,1.);
  float area=mix(sprig.a,detail.a,.278);
  if(area<(.315+.248*grazing)*clip)discard;
  float green=dot(base,vec3(.253,.675,.072));
  base=mix(base,vec3(green)*vec3(.957,1.033,.787),mix(.52,.114,pane));
  float mottling=fbm(uv*.79);
  base*=.713+(.266*mottling)+clip*(sprig.b+.497*detail.b-.789)*.856;
  vec3 leaf=vec3(sprig.rg-.5,detail.r-.5);
  N=normalize(N*.358+vec3(.034,-.022,.508)+leaf*1.266*clip);
  materialShine=.086*area;
 }
#endif
 diff=max(0.,dot(sun,N));
 float visibility=cloudSun(P);
 float lit=diff>0.?shadow(P,geomN)*visibility:0.;
 vec3 refl=reflect(dir,N);
 if(kind==15){
  float rim=pow(1.-clamp(dot(N,-dir),0.,1.),3.);
  base+=vec3(.079,.083,.104)*rim;
 }else if(kind==1 || kind==25){
  float f=pow(1.-max(0.,dot(-dir,N)),3.);
  float strip=fbm(P.xy*.15);
  vec3 sk=skyColor(refl);
  float fresnel=.18+smoothstep(-.312,.622,refl.z)*.375+f*.344;
  // Silhouettes of the grounds reflected at the lower edge of glazing.
  float row=fbm((P.xy+refl.xy*19.)*.093);
  float outline=.038+.206*row+.027*noise(P.xy*1.36)-P.z*.013;
  vec3 backdrop=mix(vec3(.152,.189,.137),sk,smoothstep(outline-.049,outline+.018,refl.z));
  backdrop=mix(backdrop,vec3(.425,.411,.376),1.-smoothstep(-.37,-.091,refl.z));
  base=mix(base*vec3(.711,.765,.807),backdrop*(.742+.336*strip),fresnel);
  vec2 roomPlane=q+vec2(abs(N.x)>.65?dir.y:dir.x,dir.z)*.564/max(.143,dot(-dir,N));
  float blinds=smoothstep(.43,.51,pane)*smoothstep(.38,.53,.5+.5*cos(roomPlane.y*1.633+pane*12.81));
  float slat=cos(roomPlane.y*63.)*(1.-smoothstep(.029,.117,fwidth(roomPlane.y)));
  base=mix(base,vec3(.579,.533,.433)+slat*.058,blinds*(.22-.17*f));
  base*=.818+pane*.276;
  float dust=fbm(vec2(q.x*11.,q.y*1.8));
  base+=vec3(.071,.062,.053)*(dust-.5);
  base+=.74*keyTint*visibility*pow(max(.00001,dot(sun,refl)),53.);
  if(kind==25){
   vec3 reflection=backdrop*vec3(.769,.909,.968);
   float canopy=smoothstep(.25,.491,refl.z);
   float beam=smoothstep(.42,.468,abs(fract((P.x+refl.x*(7.53-P.z)/max(.07,refl.z))/1.487+.5)-.5));
   reflection*=1.-.528*beam*canopy;
   vec3 inside=lobby(P,dir);
   float glazing=.251+f*.394+.246*canopy+.058*strip;
   base=mix(inside,reflection,glazing)+vec3(.037,.044,.039)*dust;
  }
 }else if(kind==2){
  // The reed-fringed lake is greener than the river behind the floodplain.
  float farWater=smoothstep(680.,765.,P.y);
  float bands=fbm(P.xy*vec2(.053,.68));
  vec3 deep=mix(vec3(.148,.354,.358),vec3(.409,.407,.324),farWater);
  vec3 shallow=mix(vec3(.438,.611,.573),vec3(.713,.693,.584),farWater);
  base=mix(deep,shallow,clamp(bands*.76+.414*refl.z-.19,0.,1.));
 }else if(kind==12){
  vec2 uv=vec2(P.x*.84+P.y*.6,P.z-.45*P.x);
  float fine=1.-smoothstep(6.,35.,dist);
  float fleck=noise(uv*28.39);
  base*=.798+.345*fbm(uv*3.7)+fine*(.219*(fleck-.5)+.135*(noise(uv*55.)-.5));
  base+=fine*vec3(.038,.048,.018)*smoothstep(.53,.92,fleck);
  base+=vec3(.041,.052,.006)*smoothstep(.87,1.,dot(-dir,sun))*phase.x*visibility;
 }else if(kind==39){
  // Two oblique planes prevent long streaks on a cylindrical bole. The
  // larger peeling patches and fine fibre texture fade independently.
  vec2 bark=vec2(dot(P.xy,vec2(.821,.572)),P.z);
  vec2 crossGrain=vec2(dot(P.xy,vec2(-.572,.821)),P.z);
  float warp=fbm(bark*vec2(5.2,1.9))-.5;
  vec2 patchUV=bark*vec2(8.6,3.9)+warp*.78;
  float mask=fbm(patchUV)*.58+.42*fbm(crossGrain*vec2(9.5,3.7));
  float scale=1.-smoothstep(7.,29.,dist);
  float fleck=smoothstep(.505,.593,mask)-.49*smoothstep(.425,.501,mask);
  float grain=noise(bark*vec2(91.,13.)+warp*4.)*.63+.37*noise(crossGrain*vec2(87.,12.));
  base=mix(base,vec3(.634,.611,.514),scale*max(0.,fleck)*.834);
  base*=.854+.266*mask+scale*((grain-.5)*.391-.137*(1.-smoothstep(.377,.421,mask)));
  base*=.694+.306*smoothstep(.04,.64,P.z);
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
 }else if(kind==34){
  // Weathered roof felt. Bleaching follows the individual membrane strips.
  vec2 uv=q*vec2(.77,.427);
  float mineral=fbm(uv*1.36)+.27*(noise(floor(uv)+.54)-.5);
  float fade=smoothstep(.538,.774,mineral);
  float wear=smoothstep(.451,.828,fbm(q*6.82));
  base*=.945+.071*noise(floor(uv)+.77)+.083*(mineral-.416);
  base+=vec3(.219,.205,.186)*(fade*(.23+wear)+.193*wear)*(base.r>.55?.37:1.);
  base*=1.-.134*grid(uv,.009);
  materialShine*=.24;
 }else if(kind==30){
  // Worn EPDM track and court coating, with coarse speckles fading at distance.
  float grit=(noise(q*139.)-.484)*(1.-smoothstep(1.,11.,dist));
  base*=.899+.172*fbm(q*.45)+.286*grit;
  base+=vec3(.052,.044,.031)*smoothstep(.43,.81,fbm(q*vec2(2.1,.24)));
  if(P.y>118.&&P.y<184.&&P.x>51.5&&P.x<142.5&&P.z<.099){
   float patina=smoothstep(.356,.817,fbm(q*.28+.22*noise(q*3.11)));
   float worn=1.-smoothstep(1.19,3.134,length((P.xy-vec2(111.53,167.14))*vec2(1.,1.34))+.941*fbm(q*1.41));
   base=mix(base,vec3(.673,.644,.593),.241*patina);
   base=mix(base,vec3(.597,.373,.313),worn*smoothstep(.259,.777,noise(q*1.131))*.68);
  }
  materialShine*=.306;
 }else if(kind==3||kind==31){
  if(kind==31&&P.z>11.9&&P.z<12.3){
   // Faded turf at the edges of the teaching roof. Keep field markings intact.
   float traffic=fbm(q*.79+.31*noise(q*6.));
   base=mix(base,vec3(.587,.545,.439),smoothstep(.665,.842,traffic)*.857);
  }
  float cut=.028*cos(q.x*2.87+.14*sin(q.y));
  base*=.827+.338*fbm(q*.343)+cut;
  base=mix(base,vec3(.533,.453,.301),(kind==31?.058:.211)*smoothstep(.52,.718,fbm(q*.109)));
 }else if(kind==38){
  vec2 slab=q/vec2(.60,.30);
  float nearFade=1.-smoothstep(.24,.9,max(fwidth(slab.x),fwidth(slab.y)));
  base*=.945+.095*fbm(q*.72)+.035*(noise(q*42.)-.5)
       +nearFade*(.078*(noise(floor(slab)+.38)-.47)-.209*grid(slab,.012));
 }else if(kind==35 || kind==36){
  // One square of basket weave is two short blocks laid at right angles
  // to the next pair. Measure derivatives before the alternating rotation.
  vec2 cell=q/.24;
  vec2 aa=max(fwidth(cell)*.67,vec2(.001));
  vec2 uv=fract(cell);
  bool turn=kind==35 && mod(dot(floor(cell),vec2(1.)),2.)>0.;
  if(turn){uv=uv.yx;aa=aa.yx;}
  if(kind==36)uv.x=fract(uv.x+.5*floor(uv.y*2.));
  vec2 id=floor(cell)*2.+vec2(floor(uv.y*2.),turn?1.:0.);
  uv.y=fract(uv.y*2.);aa.y*=2.;
  vec2 edge=min(uv,1.-uv);
  vec2 gap=vec2(.013,.026);
  vec2 grout=1.-smoothstep(gap-aa,gap+aa,edge);
  float sharp=1.-smoothstep(.41,1.14,max(aa.x,aa.y));
  base*=.89+.154*fbm(q*.747)+sharp*(.187*(noise(id)-.43)-.386*max(grout.x,grout.y));
 }else if(kind==4 || kind==8 || kind==5 || kind==27 || kind==28){
  base*=.977+.045*fbm(q*.48)+.034*(noise(q*45.)-.5);
  if(kind==4)base*=1.-.162*grid(q/vec2(2.45,1.45),.004);
  if(kind==8){
   base*=.935+.094*noise(floor(q/4.5*5.)+.5);
   if(P.y<-.8 && P.y>-32. && abs(P.x)<51. && abs(geomN.z)>.96){
    // Fine pressed pavers inside the gate fan. Fade the joints before
    // individual blocks fall below pixel size in the overhead views.
    bool east=P.x>41.1 && P.x<50.62 && P.y<-9.16 && P.y>-13.8;
    vec2 st=east?q/vec2(.313,.191):mat2(.98486,-.17334,.17334,.98486)*q/vec2(.461,.277);
    float nearFade=1.-smoothstep(.27,.88,fwidth(st.y));
    st.x+=.5*mod(floor(st.y),2.);
    base*=1.+nearFade*(.083*(noise(floor(st))-.5)-.158*grid(st,.018));
    base*=.956+.086*fbm(q*.671);
   }
  }
  if(kind==5)base*=.855+.24*fbm(q*.12);
 }else if(kind==9){
  vec2 st=q/vec2(.327,.112);
  vec2 wid=fwidth(st);
  st.x+=.5*mod(floor(st.y),2.);
  float bw=grid(st,.041);
  base=mix(base,base*1.56,bw*.68);
  base+=.041*(noise(floor(st))-.5)*(1.-smoothstep(.35,1.3,wid.y));
 }else if(kind==11){
  base*=1.-.091*grid(q/.155,.019)+.019*(noise(floor(q/.155))-.5);
 }else if(kind==23){
  vec2 grain=q*vec2(188.,261.)+P.z*76.;
  float fleck=(noise(grain)-.51)*.38+(noise(grain*.24)-.5)*.175;
  base*=1.+fleck*(1.-smoothstep(5.,24.,dist));
 }else if(kind==22){
  base=mix(base,skyColor(refl),.19);
  base+=vec3(.063,.056,.044)*fbm(q*2.);
 }else if(kind==10){
  base=mix(vec3(.823,.85,.842),skyColor(refl),.21);
  base+=.32*keyTint*visibility*pow(max(.001,dot(sun,refl)),16.);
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
 if(kind!=12&&kind!=6&&kind!=20&&kind!=21&&kind!=24&&kind!=25){
  float grey=dot(base,vec3(.253,.675,.072));
  base=mix(base,vec3(grey),.147);
 }
 float hemi=.53+.47*N.z;
 vec3 ambient=ambientTint*mix(.666,.951,hemi);
 vec2 canopyUV=(P.xy-canopyDomain.xy)*canopyDomain.z*vec2(1.,.5);
 if(P.z<4.2 && all(lessThan(abs(canopyUV-.5),vec2(.5)))){
  float visible=textureLod(canopyMap,canopyUV,0.).r;
  float nearGround=1.-smoothstep(.14,4.2,P.z);
  ambient*=1.-(1.-visible)*nearGround*(kind==39?.483:1.);
 }
 vec3 key=keyTint*lit*pow(diff,.732);
 vec3 electric=localLights(P,N);
 vec3 c=base*(ambient+key+electric);
 if(kind==5&&P.y<0.)c+=base*vec3(.071,.057,.029)*phase.y;
 float fresnel=pow(clamp(1.+dot(N,dir),0.,1.),4.);
 if(materialShine>.001){
  float spec=pow(max(0.,dot(refl,sun)),36.);
  c+=materialShine*(.562*lit*spec*keyTint+(.121+.37*fresnel)*ambient+electric*.137);
 }
 if(kind==5 || kind==8 || kind==4 || kind==27){
  c+=vec3(.047,.045,.041)*fresnel*(phase.x+phase.y*.33);
 }
 if(actorSpan>0. && kind!=15 && abs(P.z-feet.z)<.33){
  float contact=exp(-dot(P.xy-feet.xy,P.xy-feet.xy)*9.-abs(P.z-feet.z)*10.);
  c*=1.-.41*contact;
 }
 if(kind==1){
  // Keep most offices dark, and illuminate whole panes instead of per-pixel
  // noise. Lower lobby lights stay visible through the glazed entrance.
  float occupied=pane<.066&&P.z>1.3?.558:0.;
  vec3 room=mix(vec3(1.,.702,.422),vec3(1.,.922,.78),fract(pane*127.91));
  float litRoom=occupied*phase.y*(.824+.151*cos(P.z*1.42));
  c=base*(mix(vec3(.483,.503,.535),vec3(.981),phase.x)+key*.294+electric*.188)+litRoom*room;
 }else if(kind==25){
  c=base*(vec3(.903,.916,.926)+key*.135+electric*.068+phase.y*vec3(.233,.112,.031));
 }
 if(kind==6)c=base*(ambient*1.14+keyTint*visibility*.48*abs(dot(N,sun))+electric);
 if(kind==2)c=mix(base*(ambient+.74*key),skyColor(refl),.33);
 if(kind==12){
  c+=base*(.053+.084*hemi)*ambientTint;
  c+=vec3(.046,.039,.011)*lit*(.41+.59*max(0.,N.z))*phase.x;
  c+=base*keyTint*.351*pow(max(0.,dot(dir,sun)),6.)*lit;
 }
 if(kind==18 || kind==19)c=base*(.92+1.87*phase.y);
 if(kind==20)c=base*(.75+2.16*phase.y);
 if(kind==32){
  float glow=smoothstep(11.,91.,dist)*phase.y;
  c+=vec3(.28,.016,.007)*phase.y+vec3(.978,.034,.021)*glow;
  c*=1.-.21*grid((abs(N.x)>.6?P.yz:P.xz)/.026,.081);
 }
 if(kind==33)c=vec3(1.,.934,.742)*1.386;
 if(kind==21){
  vec2 dotGrid=(abs(N.x)>.6?P.yz:P.xz)/.026;
  float pin=1.-smoothstep(.298,.48,length(fract(dotGrid)-.5));
  float mask=mix(.634+.566*pin,1.,smoothstep(.21,.61,fwidth(dotGrid.x)));
  vec3 led=mix(vec3(2.476,.501,.382),vec3(4.53,1.016,.819),smoothstep(19.,62.,dist)*phase.y);
  c=led*(.833+.491*phase.y)*mask;
 }
 if(kind==24){
  float stripe=smoothstep(.136,.286,refl.z)+.34*cos(P.z*27.+refl.x*5.);
  c+=vec3(.229,.166,.061)+vec3(.268,.229,.157)*stripe+keyTint*visibility*pow(max(.0,dot(sun,refl)),8.);
 }
 if(kind==22)c+=vec3(.088,.12,.124)*(.3+.7*phase.x);
 float glow=phase.z*smoothstep(-.073,.062,solar.z)*smoothstep(.28,1.,dot(solar,dir));
 float fog=1.-exp(-(.00118+phase.z*.00131+phase.y*.000434)*dist*pow(dist/280.,.38)-glow*.00142*dist);
 vec3 haze=mix(horizon,zenith,.224)+vec3(.382,.212,.067)*phase.z*pow(max(0.,dot(solar,dir)),4.);
 haze=mix(haze,vec3(1.066,.885,.691),glow*.437);
 c=mix(c,haze,min(.945,fog));
 FragColor=vec4(c,kind==10?.744:kind==22?.552:1.);
#endif
}
#endif
