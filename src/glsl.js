export const N=`
float h1(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return n2(p)*.55+n2(p*2.03+7.)*.28+n2(p*4.1+3.)*.17;}
const vec3 MOON=vec3(-.42,.40,-.81);
vec3 sky(vec3 d){float h=clamp(d.y,0.,1.);vec3 c=mix(vec3(.040,.075,.115),vec3(.006,.012,.030),smoothstep(0.,.42,h));float m=max(dot(d,normalize(MOON)),0.);return c+vec3(.30,.40,.52)*(pow(m,6.)*.10+pow(m,60.)*.25);}
`;
export const PV=`varying vec3 vP;varying vec3 vN;void main(){vP=position;vN=normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`;
/* sea: colour by depth zone, moonlight on moving ripples */
export const SEA=`precision highp float;varying vec3 vP;uniform float uTime,uS;uniform sampler2D tS;uniform vec2 uWH;${N}
void main(){vec2 k=vec2(vP.x,-vP.z),u=vec2(k.x/uWH.x+.5,.5-k.y/uWH.y);vec4 t=texture2D(tS,u);float sd=(t.r*255.-128.)/127.*40.,dz=t.g;
vec3 V=vP-cameraPosition;float D=length(V);V/=D;
vec3 c=mix(vec3(.0070,.040,.062),vec3(.0045,.024,.052),smoothstep(0.,.35,dz));c=mix(c,vec3(.0022,.0095,.028),smoothstep(.35,.95,dz));
float sh=exp(sd*.42);c+=vec3(.014,.095,.112)*sh*.62;
float f=1./(1.+D*.0045);vec2 q=k*uS;float e=.07;
float a=fb(q+uTime*.10),b=fb(q*1.7-uTime*.13+9.);vec2 g=vec2(fb(q+vec2(e,0)+uTime*.10)-a,fb(q+vec2(0,e)+uTime*.10)-a)/e+vec2(fb(q*1.7+vec2(e,0)-uTime*.13+9.)-b,fb(q*1.7+vec2(0,e)-uTime*.13+9.)-b)/e;
vec3 n=normalize(vec3(-g.x*.42*f,1.,g.y*.42*f));vec3 r=reflect(V,n);r.y=abs(r.y);float fr=.03+.97*pow(1.-max(dot(-V,n),0.),5.);
c+=sky(r)*fr*1.15;float s=max(dot(r,normalize(MOON)),0.);c+=vec3(.62,.80,1.)*(pow(s,26.)*.13+pow(s,150.)*.40);
vec2 e2=uWH*.5-abs(k);float ed=smoothstep(0.,uWH.x*.13,min(e2.x,e2.y)+n2(k*.05)*18.-9.);vec3 hz=sky(vec3(V.x,abs(V.y)*.3,V.z));
c=mix(hz*.55,c,ed);gl_FragColor=vec4(c,1.);}`;
export const LAND=`precision highp float;varying vec3 vP;varying vec3 vN;uniform float uTime;uniform sampler2D tS;uniform vec2 uWH;${N}
void main(){vec2 k=vec2(vP.x,-vP.z),u=vec2(k.x/uWH.x+.5,.5-k.y/uWH.y);float sd=(texture2D(tS,u).r*255.-128.)/127.*40.;vec3 V=normalize(vP-cameraPosition);
float top=step(.5,vN.y);float gr=fb(k*.9)*.5+fb(k*.13)*.5;
vec3 c=mix(vec3(.024,.029,.043),vec3(.050,.052,.062),gr);c*=.80+.45*smoothstep(30.,0.,sd);
c+=vec3(.20,.27,.34)*exp(-max(sd,0.)*2.2)*.42;
float l=max(dot(vN,normalize(MOON)),0.);vec3 w=vec3(.060,.076,.105)*(.35+1.8*l);c=mix(w,c,top);
vec2 e2=uWH*.5-abs(k);float ed=smoothstep(0.,uWH.x*.13,min(e2.x,e2.y)+n2(k*.05)*18.-9.);vec3 hz=sky(vec3(V.x,abs(V.y)*.3,V.z));
gl_FragColor=vec4(mix(hz*.55,c,ed),1.);}`;
export const RIB_V=`attribute vec2 a;varying vec2 q;void main(){q=a;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`;
export const RIB=`precision highp float;varying vec2 q;uniform float uTime,uA,uD,uL,uGo;uniform vec3 uC;void main(){float s=1.-abs(q.y);float e=smoothstep(0.,.5,s);float d=uD>.5?smoothstep(.0,.08,abs(fract(q.x/5.-uTime*.12)-.5)-.22):1.;float en=smoothstep(0.,uL*.10,q.x)*smoothstep(0.,uL*.10,uL-q.x)*step(q.x,uL*uGo);gl_FragColor=vec4(uC*(.35+.65*e)*d,uA*e*d*en);}`;
/* curtain of light on a held coast. mix colour a->b with a sweep */
export const CUR=`precision highp float;varying vec2 q;uniform float uTime,uA,uK,uL,uX;uniform vec3 uC0,uC1;void main(){float f=step(q.x,uL*uK);float fr=exp(-pow((q.x-uL*uK)/(uL*.02+.6),2.))*step(.001,uK)*step(uK,.999);vec3 c=mix(uC0,uC1,f);float st=uX>.5?step(.5,fract((q.x+q.y*6.)*.22)):1.;float v=q.y;float a=pow(clamp(1.-v,0.,1.),1.7)*.62+smoothstep(.06,.0,v)*.6;gl_FragColor=vec4((c+vec3(1.,.9,.7)*fr*1.6)*(.8+.2*sin(q.x*.5+uTime)),a*uA*mix(.25,1.,st));}`;
export const FS=`out vec2 q;void main(){q=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`;
export const BL=`precision highp float;uniform sampler2D uS;uniform vec2 uD;uniform float uTh;in vec2 q;out vec4 o;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-6;i<7;i++){float k=exp(-float(i*i)/14.);vec3 s=min(texture(uS,q+uD*float(i)).rgb,vec3(12.));c+=max(s-uTh,0.)*k;w+=k;}o=vec4(c/w,1.);}`;
export const PO=`precision highp float;uniform sampler2D uS,uB1,uB2;uniform float uFade,uTime;uniform vec3 uFc;in vec2 q;out vec4 o;
vec3 film(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture(uS,q).rgb+texture(uB1,q).rgb*.55+texture(uB2,q).rgb*.65;c=film(c*1.12);vec2 e=q-.5;c*=1.-dot(e,e)*.34;c=mix(c,uFc,uFade);
c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c));c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233))+uTime)*43758.5)-.5)*.014;o=vec4(c,1.);}`;
/* open sea for the tanker scene, metres */
export const OC=`precision highp float;varying vec3 vP;uniform float uTime;uniform vec4 uL[12];${N}
float ht(vec2 p){float t=uTime;return fb(p*.018+vec2(t*.05,t*.03))*2.2+fb(p*.06-vec2(t*.10,0.))*.75+n2(p*.25+t*.4)*.12;}
void main(){vec2 k=vP.xz;vec3 V=vP-cameraPosition;float D=length(V);V/=D;float e=.6+D*.002;float a=ht(k);vec2 g=vec2(ht(k+vec2(e,0))-a,ht(k+vec2(0,e))-a)/e;float f=1./(1.+D*.0011);vec3 n=normalize(vec3(-g.x*2.4*f,1.,-g.y*2.4*f));vec3 r=reflect(V,n);r.y=abs(r.y);float fr=.03+.97*pow(1.-max(dot(-V,n),0.),5.);
vec3 c=vec3(.006,.026,.040)+vec3(.004,.030,.036)*smoothstep(.0,3.,a);c+=sky(r)*fr*1.3;float s=max(dot(r,normalize(MOON)),0.);c+=vec3(.62,.80,1.)*(pow(s,30.)*.20+pow(s,220.)*1.3);
for(int i=0;i<12;i++){vec3 q=vec3(uL[i].x,18.,uL[i].y)-vP;float d=length(q);float m=max(dot(r,q/d),0.);c+=vec3(1.,.62,.26)*uL[i].z*(pow(m,40.)*46./(d+30.)+7./(d*d*.02+60.));}
c=mix(c,sky(vec3(V.x,.02,V.z)),1.-exp(-pow(D/2600.,2.)));gl_FragColor=vec4(c,1.);}`;
