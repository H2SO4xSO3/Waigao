#version 430
in vec2 screen;
out vec4 result;
uniform sampler2D src;
uniform sampler2D zbuf;
uniform sampler2D typeLayer;
uniform float focal; uniform float nearZ;
uniform float alpha;
uniform float dim;
uniform float endDim;
uniform float offset;
uniform float fade;
uniform float full;
float linearZ(vec2 pt){
 float d=texture(zbuf,pt).x;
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
  float rad=clamp(focal*size.x*1.48/z,3.6,44.);
  for(int i=0;i<12;i++){
   float a=float(i)*2.399963;
   vec2 dq=vec2(cos(a),sin(a))*rad*(float(i)+1.)/12.;
   vec2 dp=dq*p;
   float A=z-linearZ(uv+dp), B=z-linearZ(uv-dp);
   float d=length(dq)*z/(size.x*focal);
   float bias=.04*d+.00001*z;
   float a1=(A-bias)/sqrt(A*A+d*d);
   float b1=(B-bias)/sqrt(B*B+d*d);
   float w=1.-smoothstep(.15,3.68,min(abs(A),abs(B)));
   ao+=max(0.,a1+b1)*w;
  }
 }
 col*=1.-min(.51,ao*.037);
 col=mix(vec3(dot(col,vec3(.2126,.7152,.0722))),col,1.092);
 col=(col-.5)*1.069+.502;
 col*=1.-.058*dot(screen*vec2(.82,1.),screen*vec2(.82,1.));
 col+=vec3(-.012,.006,.026)*max(0.,1.-col.g*1.25);
 col+=vec3(.022,.009,-.001)*pow(max(0.,col.r),2.);
 col=mix(col,vec3(.04,.116,.18),dim*(.008+.78*(1.-smoothstep(-.1,.36,uv.y))*(1.-smoothstep(.23,.85,uv.x))));
 col=mix(col,vec3(.023,.134,.229),endDim*(.77-.18*uv.y));
 if(alpha>0.){
  vec2 txtuv=vec2(uv.x,1.-uv.y-offset);
  vec4 artwork=texture(typeLayer,txtuv);
  col=mix(col,artwork.rgb,artwork.a*alpha);
 }
 col=mix(vec3(.015,.059,.116),col,fade);
 result=vec4(col,1.);
}
