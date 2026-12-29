#version 430
// Optical integration in kilometres. RGB holds accumulated linear radiance,
// A holds the fraction of sun, stars and atmosphere visible behind the cloud.
in vec2 screen;
out vec4 result;
uniform sampler3D field;
uniform sampler2D castMap;
uniform vec3 solar, phase, horizon, zenith;
uniform float minute;
uniform int tier,ground;
const float period=6.144;
const float floorZ=1.13,topZ=2.82;
const vec2 centre=vec2(0.,.15);
const vec2 wind=vec2(2.,1.)/1440.;
vec3 scroll;
vec2 pulse;
vec4 cloudNoise(vec3 q){return textureLod(field,q,0.);}
float sat(float f){return clamp(f,0.,1.);}

// A moist lower deck with an irregular flat base, shear and cauliflower tops.
// The vertical profile depends on the weather field, not just height.
float density(vec3 p,bool detailed){
 float h=(p.z-floorZ)/(topZ-floorZ);
 if(h<=0.||h>=1.)return 0.;
 vec3 q=p/period+scroll;
 vec4 weather=cloudNoise(vec3(q.xy,.137+scroll.z));
 // A broad humidity band crosses tile borders. M * (2,1) = (1,0),
 // so its wind displacement still wraps exactly over one day.
 vec2 band=mat2(.66,-.18,-.32,.36)*q.xy;
 float moisture=cloudNoise(vec3(band,.287+.051*pulse.y)).r-.5;
 vec4 curl=cloudNoise(q*2.+vec3(.2,.41,.17));
 q.xy+=.062*(curl.gb-.5)-vec2(.062,.038)*h*h;
 q.z+=.037*(curl.r-.5);
 vec4 a=cloudNoise(q);
 float base=.027+.075*weather.b+.039*weather.a+.023*curl.r;
 float shelf=smoothstep(base-.041,base+.073,h);
 float cap=max(.082,.106+.855*weather.r+.166*weather.g+.28*moisture);
 float vertical=.398*(1.-shelf)+.432*smoothstep(.165,cap+.117,h);
 float billows=.502*a.r+.236*a.g+.262*a.b;
 float d=billows+.494*(weather.r-.5)+.113*(curl.r-.48)-.571-vertical;
 d+=.119*(weather.g-.437)+.044*(weather.a-.48)+.179*moisture;
 if(d<-.134)return 0.;
 vec3 r=q*4.+vec3(.049*pulse,.062*pulse.y);
 r+=.074*(curl.bra-.5);
 vec4 small=cloudNoise(r);
 float roll=.544*small.g+.456*small.b;
 d+=.309*(roll-.51)+.161*(a.a-.55)+.119*(small.r-.54);
 if(detailed&&d>-.064){
  vec4 edge=cloudNoise(r*3.+vec3(.041*pulse.y,-.058*pulse.x,0.)+.138*small.bar);
  d+=.15*(edge.g-.51)+.093*(edge.b-.519)+.12*(edge.r-.55);
  vec4 lace=cloudNoise(r*9.+.14*edge.rgb);
  d+=.077*(lace.b-.515)+.054*(lace.r-.522);
 }
 return smoothstep(.0,.139,d)*shelf*(1.-smoothstep(.83,1.,h));
}

// Integrate towards the main illuminant at increasingly wide intervals.
// A second, broader scattering lobe lets light enter a cloud from the sides.
float extinction(vec3 p,vec3 L){
 float tau=0.;
 float s=.014,stepSize=.047;
 for(int i=0;i<(tier==2?7:tier==1?6:5);i++){
  vec3 u=p+L*s;
  if(u.z>topZ||u.z<floorZ)break;
  tau+=density(u,i<2&&tier>0)*stepSize;
  s+=stepSize*1.281;
  stepSize*=1.71;
  if(tau>.71)break;
 }
 return 19.1*tau;
}
float projectedShadow(vec2 xy){
 vec3 key=solar.z>=0.?solar:-solar;
 if(key.z<.045)return 1.;
 // Keep the same height planes as the sun moves. Rounding a variable
 // sample count relocated every plane at once and made the lawn flicker.
 const int samples=88;
 const float stepZ=(topZ-floorZ)/float(samples);
 float sum=0.;
 for(int i=0;i<samples;i++){
  float z=floorZ+stepZ*(float(i)+.5);
  sum+=density(vec3(xy+key.xy*(z/key.z),z),true);
  if(sum*stepZ>.47*key.z)break;
 }
 float strength=solar.z<0.?.47:1.;
 return mix(1.,exp(-sum*stepZ*13.2/key.z),strength*smoothstep(.045,.174,key.z));
}
// The disc subtends a finite angle. Filter its footprint on the ground
// once per clock tick rather than filtering at every shaded surface pixel.
float penumbra(vec2 uv){
 float z=max(.12,abs(solar.z));
 vec2 along=normalize(solar.xy);
 vec2 across=vec2(along.y,-along.x);
 vec2 r=.00465*1.53/(.68*z)*vec2(min(1./z,2.17),1.);
 float sum=0.;
 const float weights[5]=float[5](1.,4.,6.,4.,1.);
 for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++){
  vec2 offset=.51*(along*r.x*float(x)+across*r.y*float(y));
  sum+=weights[x+2]*weights[y+2]*textureLod(castMap,uv+offset,0.).r;
 }
 return sum/256.;
}
float hg(float g,float cosine){
 float x=1.+g*g-2.*g*cosine;
 return (1.-g*g)/(x*sqrt(x));
}
void main(){
 if(ground==2){result=vec4(penumbra(screen*.5+.5));return;}
 float angle=minute*.00436332313;
 pulse=vec2(cos(angle),sin(angle));
 scroll=vec3(.213,.427,.337)+vec3(-wind*minute,.037*pulse.x);
 if(ground!=0){
  result=vec4(projectedShadow(centre+screen*.34));return;
 }
 // Stereographic dome: smooth sampling through the zenith, no azimuth seam.
 float r2=dot(screen,screen);
 vec3 dir=vec3(2.*screen,1.-r2)/(1.+r2);
 if(dir.z<.041){result=vec4(0.,0.,0.,1.);return;}
 float day=phase.x,dusk=phase.z;
 float sunset=smoothstep(-.079,.047,solar.z);
 float moon=smoothstep(.079,.29,-solar.z);
 vec3 L=solar.z>-.079?solar:-solar;
 float mu=clamp(dot(dir,L),-1.,1.);
 vec3 light=mix(vec3(1.11,.458,.151),vec3(.958,.94,.89),smoothstep(.01,.46,solar.z))*sunset;
 if(solar.z<-.079)light=vec3(.034,.054,.092)*moon;
 float scatter=.468+.236*hg(.448,mu)+.052*hg(.827,mu)+.192*hg(-.36,mu);
 vec3 cold=mix(vec3(.006,.011,.019),vec3(.175,.215,.276),day);
 vec3 warm=mix(vec3(.018,.021,.043),vec3(.452,.525,.619),day);
 vec3 rim=mix(vec3(.029,.045,.096),vec3(.569,.643,.771),day);
 float toward=pow(max(0.,dot(dir,solar)),5.);
 cold=mix(cold,vec3(.074,.077,.12),.8*dusk);
 warm=mix(warm,vec3(.299,.193,.238),.79*dusk);
 rim=mix(rim,vec3(.941,.566,.399)+vec3(.296,.222,.115)*toward,dusk);
 float entry=floorZ/dir.z;
 float exitDist=min(24.,topZ/dir.z);
 float grazing=1.-smoothstep(.105,.54,dir.z);
 int count=(tier==2?96:tier==1?64:34)+int(grazing*(tier==2?97.:tier==1?56.:33.));
 float ds=max(0.,exitDist-entry)/float(count);
 float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))));
 float t=entry+ds*(.095+.81*jitter);
 vec3 radiance=vec3(0.);
 float trans=1.;
 for(int i=0;i<count;i++,t+=ds){
  vec3 p=vec3(centre,0.)+t*dir;
  float d=density(p,true);
  if(d<=.001)continue;
  float tau=extinction(p,L);
  float h=sat((p.z-floorZ)/(topZ-floorZ));
  vec3 diffuse=mix(cold,warm,smoothstep(.044,.482,h));
  // Dense stacks receive less skylight below their crowns.
  float overhead=density(p+vec3(0.,0.,.124),false);
  diffuse*=1.-.215*overhead;
  diffuse*=1.-dusk*.29*(1.-h);
  // Let directional rim light vanish through the change of illuminant.
  diffuse+=rim*.137*exp(-.51*tau)*(sunset+moon);
  float direct=exp(-tau)*scatter;
  float indirect=.239*exp(-.227*tau)+.089*exp(-.066*tau);
  float powder=mix(.329,1.,1.-exp(-d*5.92));
  vec3 source=diffuse+light*(.858*direct+indirect)*powder;
  float alpha=1.-exp(-17.8*d*ds);
  radiance+=trans*alpha*source;
  trans*=1.-alpha;
  if(trans<.002){trans=0.;break;}
 }
 // More distant layers pick up the colour of the air in front of them.
 float aerial=1.-exp(-mix(.092,.065,dusk)*max(0.,entry-1.));
 vec3 haze=mix(horizon,zenith,.211)+toward*vec3(.295,.197,.092)*dusk;
 radiance=mix(radiance,haze*haze*(1.-trans),aerial);
 float horizonWeight=smoothstep(.055,.203,dir.z);
 radiance*=horizonWeight;
 trans=1.-(1.-trans)*horizonWeight;
 // Thin, wind-sheared ice crystals above the lower deck.
 if(trans>.017&&dir.z>.09){
  float w=0.;
  for(int k=0;k<3;k++){
   float h=4.65+.144*float(k);
   vec3 p=dir*(h/dir.z)+vec3(centre,0.);
   vec3 uv=p/period;
   uv.xy=mat2(.413,-.36,.287,1.236)*uv.xy+scroll.xy;
   uv.xy+=.071*(cloudNoise(uv*2.).rg-.5);
   vec4 a=cloudNoise(uv);
   vec4 b=cloudNoise(uv*4.+vec3(.142*pulse.yx,.06*float(k)));
   w+=smoothstep(.571,.91,.771*a.r+.191*a.a+.224*b.r-.108);
  }
  float silk=w*.077*smoothstep(.12,.52,dir.z);
  radiance+=trans*silk*(rim*.873+light*(.342+.348*toward));
  trans*=1.-silk;
 }
 result=vec4(radiance,trans);
}
