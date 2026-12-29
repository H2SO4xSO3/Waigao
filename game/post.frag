#version 430
in vec2 screen;
out vec4 result;
uniform sampler2D src;
uniform sampler2D zbuf;
uniform sampler2D glowTex;
uniform vec3 disc;
uniform float evening;
uniform float gold;
uniform float focal;
uniform float nearZ;
uniform float reverseZ;
uniform int samplesAO;
float linearZ(vec2 pt){
 float d=texture(zbuf,pt).x;
 if(reverseZ>.5)return nearZ/max(1.e-6,d);
 return nearZ/(1.-d*(1.-nearZ/3500.));
}
void main(){
 vec2 uv=screen*.5+.5;
 vec2 size=vec2(textureSize(src,0));
 vec2 p=1./size;
 vec3 col=texture(src,uv).rgb;
 float z=linearZ(uv);
 float ao=0.;
 if(z<800.) {
  float rad=clamp(focal*size.x*.86/z,3.6,44.);
  float angle=.98*fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))));
  vec2 turn=vec2(cos(angle),sin(angle));
  float stepLength=rad/float(samplesAO);
  mat2 spin=mat2(-.73736888,.67549029,-.67549029,-.73736888);
  for(int i=0;i<samplesAO;i++){
   float len=stepLength*(float(i)+1.);
   vec2 dq=turn*len;turn=spin*turn;
   vec2 dp=dq*p;
   float A=z-linearZ(uv+dp), B=z-linearZ(uv-dp);
   float d=len*z/(size.x*focal);
   float bias=.04*d+.00001*z;
   float a1=(A-bias)/sqrt(A*A+d*d);
   float b1=(B-bias)/sqrt(B*B+d*d);
   float w=1.-smoothstep(.11,1.48,max(abs(A),abs(B)));
   ao+=max(0.,a1+b1)*w;
  }
 }
 col*=1.-min(.49,ao*(.468/float(samplesAO)));
 vec4 bloom=texture(glowTex,uv);
 col+=bloom.rgb*(.145+.154*evening);
 // Gather only visible sky on the segment to the sun. Fade as the solar
 // disc exits the viewport so edge clamping never creates a bright stripe.
 float edge=max(abs(disc.x),abs(disc.y));
 float beam=disc.z*(1.-smoothstep(.92,1.35,edge));
 vec2 q=(screen-disc.xy)*vec2(size.x/size.y,1.);
 beam*=1.-smoothstep(.09,1.17,length(q));
 if(beam>.002&&samplesAO>4){
  int taps=samplesAO==8?12:22;
  float amount=0.;
  vec2 stepToSun=(disc.xy-screen)*(.46/float(taps));
  vec2 at=uv+stepToSun*.5;
  for(int i=0;i<taps;i++){
   amount+=texture(glowTex,at).a;
   at+=stepToSun;
  }
  float shafts=max(0.,amount/float(taps)-bloom.a*.47);
  col+=mix(vec3(1.,.915,.688),vec3(1.,.562,.197),gold)*shafts*beam*(.183+.242*gold);
 }
 col=mix(vec3(dot(col,vec3(.2126,.7152,.0722))),col,1.055);
 col=(col-.5)*mix(1.066,1.048,evening)+.502;
 col*=mix(vec3(1.),vec3(1.043,1.011,.957),evening);
 col*=1.-.058*dot(screen*vec2(.82,1.),screen*vec2(.82,1.));
 col+=vec3(-.007,.004,.016)*max(0.,1.-col.g*1.25)*(1.-evening);
 col+=vec3(.022,.009,-.001)*pow(max(0.,col.r),2.);
 // Soft highlight roll-off on the floating-point target and sub-LSB dithering.
 vec3 over=max(vec3(0.),col-.845);
 col=min(col,vec3(.845))+over/(1.+over/.155);
 float grain=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))-.5;
 result=vec4(col+grain/255.,1.);
}

