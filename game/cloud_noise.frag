#version 430
// Rendered once into a repeating 128^3 RGBA volume. All lattice counts
// divide the period exactly, including cells straddling a texture face.
in vec2 screen;
uniform float sliceZ;
out vec4 result;
vec3 seed(ivec3 cell,int size){
 uvec3 n=uvec3((cell+ivec3(size))%size);
 uint k=(n.x*1597334677u)^(n.y*3812015801u)^(n.z*2798796415u);
 k^=k>>16u;k*=0x7feb352du;k^=k>>15u;k*=0x846ca68bu;k^=k>>16u;
 return vec3(uvec3(k,k>>10u,k>>20u)&1023u)/1024.;
}
float gradient(vec3 x,int n){
 vec3 p=x*float(n);
 ivec3 i=ivec3(floor(p));
 vec3 f=fract(p),w=f*f*f*(f*(f*6.-15.)+10.);
 float sum=0.;
 for(int z=0;z<=1;z++)for(int y=0;y<=1;y++)for(int x0=0;x0<=1;x0++){
  ivec3 k=ivec3(x0,y,z);
  vec3 d=f-vec3(k),weights=mix(1.-w,w,vec3(k));
  vec3 g=seed(i+k,n)*2.-1.;
  sum+=dot(d,g)*inversesqrt(max(1.e-5,dot(g,g)))*weights.x*weights.y*weights.z;
 }
 return sum;
}
float cells(vec3 x,int n){
 vec3 p=x*float(n),f=fract(p);
 ivec3 i=ivec3(floor(p));
 float d=2.;
 for(int z=-1;z<=1;z++)for(int y=-1;y<=1;y++)for(int xx=-1;xx<=1;xx++){
  ivec3 k=ivec3(xx,y,z);
  vec3 r=vec3(k)+.07+.86*seed(i+k,n)-f;
  d=min(d,dot(r,r));
 }
 return 1.-sqrt(d);
}
void main(){
 vec3 p=vec3(screen*.5+.5,sliceZ);
 float g=gradient(p,4)+.48*gradient(p,8)+.216*gradient(p,16)+.103*gradient(p,32);
 float a=cells(p,4),b=cells(p,8),c=cells(p,16),d=cells(p,32);
 result=vec4(.5+.862*g,.715*a+.214*b+.071*c,.68*b+.234*c+.086*d,
             .076+.637*c+.287*d);
}
