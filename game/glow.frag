#version 430
in vec2 screen;
out vec4 glow;
uniform sampler2D src;
uniform sampler2D zbuf;
uniform int reverseZ;
uniform int passIndex;
uniform float evening;

// RGB is energy above the display shoulder. Alpha carries a soft sky
// visibility mask for the radial scattering pass, independent of wall colour.
vec4 extractGlow(vec2 uv){
 vec4 sampleColor=texture(src,uv);
 vec3 c=sampleColor.rgb;
 float peak=max(c.r,max(c.g,c.b));
 float excess=smoothstep(mix(.92,.74,evening),1.46,peak);
 float d=texture(zbuf,uv).r;
 float sky=reverseZ!=0?step(d,1.e-7):step(.9999999,d);
 return vec4(min(c,vec3(4.))*excess,sky*sampleColor.a*clamp(dot(c,vec3(.25,.55,.2))*.94,0.,1.));
}
void main(){
 vec2 uv=screen*.5+.5;
 vec2 texel=1./vec2(textureSize(src,0));
 if(passIndex==0){
  vec2 diag=texel*vec2(1.,1.);
  glow=.25*(extractGlow(uv+diag)+extractGlow(uv-diag)+
            extractGlow(uv+vec2(diag.x,-diag.y))+extractGlow(uv+vec2(-diag.x,diag.y)));
  return;
 }
 vec2 d=texel*(passIndex==1?vec2(1.,0.):vec2(0.,1.));
 glow=texture(src,uv)*.204164;
 glow+=(texture(src,uv-d*1.40733)+texture(src,uv+d*1.40733))*.304005;
 glow+=(texture(src,uv-d*3.29422)+texture(src,uv+d*3.29422))*.093913;
}
