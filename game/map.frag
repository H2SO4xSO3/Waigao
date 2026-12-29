#version 430
in vec3 vPos;
in vec3 vNormal;
flat in vec4 vColor;
out vec4 pixel;
uniform mat4 light;
uniform sampler2DShadow depth;
uniform float foliage;
void main(){
 vec3 p=vPos;
 vec3 c=vColor.rgb;float h=p.z;
 float n=abs(normalize(vNormal).z);
 vec3 s=(light*vec4(p+vec3(0,0,.09),1)).xyz*.5+.5;
 float lit=texture(depth,s-vec3(0.,0.,.00007));
 bool lawn=c.g>c.r*1.06&&c.g>c.b*1.25;
 vec3 color=vec3(.758,.795,.745);
 if(lawn)color=vec3(.442,.646,.466);
 else if(c.r>c.g*1.32&&h<.4)color=vec3(.831,.492,.36);
 else if(c.r>.93&&h<.4)color=vec3(.966,.941,.80);
 else if(c.r>c.b*1.075&&h<.4)color=vec3(.87,.808,.675);
 else if(c.b>c.r*1.2)color=vec3(.29,.53,.65);
 if(foliage>.5)color=vec3(.329,.538,.421)*(.85+.24*n);
 else if(h>1.)color=mix(vec3(.23,.34,.38),vec3(.393,.524,.573),min(1.,h/20.))*(.84+.16*n);
 else if(h>.23)color*=.795;
 if(vColor.a>4.9&&vColor.a<5.1)color=vec3(.408,.503,.529);
 pixel=vec4(color*(.82+.18*lit),1.);
}
