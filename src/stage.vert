#version 430
in vec3 pos; in vec3 norm; in vec4 color;
in vec4 a; in vec4 b; in vec4 c;
out vec3 vPos; flat out vec3 vNormal; flat out vec4 vColor;
uniform mat4 mvp;
uniform float clockTime;
void main(){
 vec4 q=vec4(pos,1.);
 vPos=vec3(dot(q,a),dot(q,b),dot(q,c));
 vNormal=normalize(vec3(dot(norm,a.xyz),dot(norm,b.xyz),dot(norm,c.xyz)));
 vColor=color;
 if(color.a>5.5 && color.a<6.5){
  float u=vPos.x-.14,t=clockTime*4.18879,z=vPos.z;
  vPos.y+=(.24*sin(2.21*u-t+.42*z)+.08*sin(4*u-2.*t+z))*(.17+u*.21);
  vPos.z+=(-.075+.039*sin(1.48*u-t+.32*z))*u;
  vNormal=normalize(vec3(-.62*cos(2.21*u-t+.42*z)*(.17+u*.21),1.,-.07));
 }
 gl_Position=mvp*vec4(vPos,1.);
}
