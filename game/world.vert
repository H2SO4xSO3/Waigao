#version 430
layout(location=0)in vec3 pos;
layout(location=1)in vec4 normalSeed;
layout(location=2)in vec4 color;
layout(location=3)in vec4 a;
layout(location=4)in vec4 b;
layout(location=5)in vec4 c;
out vec3 vPos;
out vec3 vNormal;
#ifdef ACTOR
layout(location=6)in vec4 bone;
layout(location=7)in vec4 weight;
uniform mat4 joints[18];
out vec4 vColor;
out float bodyZ;
uniform int firstView;
uniform vec3 viewAxis;
uniform float actorScale;
#else
flat out vec4 vColor;
flat out float pane;
out vec2 leafUV;
#endif
uniform mat4 mvp;
uniform float clockTime;
uniform float hoist;
void main(){
 vec4 q=vec4(pos,1.);
 vec3 norm=normalSeed.xyz;
#ifdef ACTOR
 ivec4 id=ivec4(bone+.5);
 mat4 f=joints[id.x]*weight.x+joints[id.y]*weight.y+joints[id.z]*weight.z+joints[id.w]*weight.w;
 vPos=(f*q).xyz;
 bodyZ=q.z/max(actorScale,.1);
 mat3 b3=mat3(f);
 mat3 dual=mat3(cross(b3[1],b3[2]),cross(b3[2],b3[0]),cross(b3[0],b3[1]));
 vNormal=normalize(dual*norm);
 if(firstView!=0){
  float w=smoothstep(.938,1.398,bodyZ);
  vPos-=viewAxis*(.187+w*.89);
  vNormal=normalize(vNormal+vec3(0.,0.,dot(vNormal,viewAxis)*w*(1.-w)*9.8));
 }
#else
 pane=normalSeed.w;leafUV=color.rg;
 vPos=vec3(dot(q,a),dot(q,b),dot(q,c));
 vNormal=normalize(vec3(dot(norm,a.xyz),dot(norm,b.xyz),dot(norm,c.xyz)));
#endif
 vColor=vec4(color.rgb,color.a*255.);
 if(vColor.a>5.5&&vColor.a<6.5){
  float u=vPos.x-.14,t=clockTime*4.18879,z=vPos.z;
  vPos.y+=(.24*sin(2.21*u-t+.42*z)+.08*sin(4*u-2.*t+z))*(.17+u*.21);
  vPos.z+=(-.075+.039*sin(1.48*u-t+.32*z))*u;
  // Lower and gather the cloth above the plinth around sunset.
  float open=smoothstep(0.,.168,hoist);
  vPos.x=.14+u*open;
  vPos.z=5.68+13.48*hoist+(vPos.z-19.16)*open;
  vNormal=normalize(vec3(-.62*cos(2.21*u-t+.42*z)*(.17+u*.21),1.,-.07));
 }
 gl_Position=mvp*vec4(vPos,1.);
}
