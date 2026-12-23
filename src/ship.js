/* A very large crude carrier, 330 m long, 60 m wide, in metres. Generic shape. */
import * as T from 'three';import {mergeGeometries as MG} from 'three/addons/utils/BufferGeometryUtils.js';
import {OC,PV,N} from './glsl.js';
const paint=(g,c)=>{g=g.index?g.toNonIndexed():g;const n=g.attributes.position.count,a=new Float32Array(n*3),k=new T.Color(c);for(let i=0;i<n;i++){a[i*3]=k.r;a[i*3+1]=k.g;a[i*3+2]=k.b}g.setAttribute('color',new T.BufferAttribute(a,3));g.deleteAttribute('uv');return g};
const bx=(w,h,d,x,y,z,c)=>{const g=new T.BoxGeometry(w,h,d);g.translate(x,y,z);return paint(g,c)},cy=(r,l,x,y,z,ax,c,s=8)=>{const g=new T.CylinderGeometry(r,r,l,s);if(ax==='x')g.rotateZ(Math.PI/2);if(ax==='z')g.rotateX(Math.PI/2);g.translate(x,y,z);return paint(g,c)};
export function vlcc(){const G=[];
 /* hull: stations along x, bow at +x */
 const st=[];for(let i=0;i<=40;i++){const u=i/40;const x=-165+330*u;const w=30*Math.pow(Math.min(1,(1-u)/.13),.55)*(u<.10?.80+.20*(u/.10):1);st.push([x,Math.max(w,.05)])}
 const lv=[[-20,.94],[-16,1],[0,1],[10,1.0]],P=[],C=[],red=new T.Color('#6d1f17'),blk=new T.Color('#1b222c');const v=(s,j,d)=>[st[s][0]+(st[s][0]>150?lv[j][0]*.12:0),lv[j][0],st[s][1]*lv[j][1]*d];
 const quad=(a,b,c,d,k)=>{for(const p of[a,b,c,a,c,d]){P.push(...p);C.push(k.r,k.g,k.b)}};
 for(let s=0;s<40;s++){for(let j=0;j<3;j++)for(const d of[1,-1]){const a=v(s,j,d),b=v(s+1,j,d),c=v(s+1,j+1,d),e=v(s,j+1,d),k=j<2?red:blk;d>0?quad(a,b,c,e,k):quad(b,a,e,c,k)}
  quad(v(s,3,1),v(s+1,3,1),v(s+1,3,-1),v(s,3,-1),new T.Color('#5a2a22'))}
 quad(v(0,0,-1),v(0,0,1),v(0,3,1),v(0,3,-1),blk);
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.computeVertexNormals();G.push(g);
 const st1='#8d8f8c',wh='#d9dcda';
 for(const z of[-5,-2.5,0,2.5,5])G.push(cy(.7,232,18,12.2,z,'x',st1));
 for(let x=-88;x<130;x+=9)G.push(bx(.7,1.6,13,x,10.9,0,'#6f7270'));
 for(let i=0;i<3;i++)G.push(cy(.55,50,8+i*5,12.6,0,'z',st1));for(const z of[-23,23])for(let i=0;i<4;i++)G.push(cy(.9,2,5+i*5,11.4,z,'y',st1));
 for(const z of[-20,20])for(let x=-85;x<125;x+=30)G.push(cy(1.5,1.6,x,10.8,z,'y',st1,10));
 for(const z of[-14,14]){G.push(cy(.8,17,16,18.5,z,'y',wh));const b=new T.CylinderGeometry(.45,.6,24,6);b.rotateZ(Math.PI/2-.12);b.translate(28,26,z);G.push(paint(b,wh))}
 G.push(bx(24,26,44,-122,23,0,wh),bx(15,5,58,-119,38,0,wh),bx(12,30,16,-146,25,0,'#22344f'),bx(5,6,8,-146,43,0,'#c9682a'),cy(.5,18,-118,49,0,'y',wh),cy(.3,9,-118,53,0,'z',wh),cy(.6,18,150,19,0,'y',wh),bx(9,3,18,143,11.5,0,st1));
 const m=MG(G.map(q=>{const o=q.index?q.toNonIndexed():q;o.computeVertexNormals();return o}));
 /* windows and lights */
 const w=[],wc=[];const add=(x,y,z,s,b)=>{w.push(x,y,z);wc.push(s,b)};
 for(let f=0;f<6;f++)for(let i=0;i<15;i++)if((f*7+i*5)%9>2)add(-109.7,14+f*3.8,-19.6+i*2.8,1.5,.8);
 for(const z of[1,-1])for(let f=0;f<6;f++)for(let i=0;i<8;i++)if((f*5+i*3)%7>2)add(-133+i*3,14+f*3.8,z*22.3,1.5,.8);
 for(let i=0;i<20;i++)add(-111.2,38.7,-26+i*2.7,1.9,1.5);
 for(let x=-95;x<150;x+=26)for(const z of[-27,27])add(x,14,z,2.4,2.0);for(const x of[-60,16,90])add(x,28,0,3.4,3.2);add(150,29,0,3,3);add(-118,58,0,3,3);
 const wg=new T.BufferGeometry();wg.setAttribute('position',new T.Float32BufferAttribute(w,3));wg.setAttribute('s',new T.Float32BufferAttribute(wc,2));return{m,wg}}
export function tankers(){const sc=new T.Scene(),U={uTime:{value:0},uL:{value:[...Array(12)].map(()=>new T.Vector4())},uPx:{value:500}};
 sc.add(Object.assign(new T.Mesh(new T.SphereGeometry(5000,32,20),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}',fragmentShader:'precision highp float;varying vec3 d;'+N+'void main(){vec3 v=normalize(d);vec3 c=sky(v);float s=step(.9975,h1(floor(v.xz/(v.y+.25)*190.)))*smoothstep(.05,.3,v.y);gl_FragColor=vec4(c+s*vec3(.35,.4,.5),1.);}'})),{frustumCulled:false}));
 const oc=new T.PlaneGeometry(9000,9000,1,1);oc.rotateX(-Math.PI/2);sc.add(new T.Mesh(oc,new T.ShaderMaterial({uniforms:U,vertexShader:PV,fragmentShader:OC})));
 const V=vlcc(),L=[];
 for(let i=0;i<11;i++){const g=new T.Group(),u={uA:{value:1},uPx:U.uPx,uTime:U.uTime};
  g.add(new T.Mesh(V.m,new T.ShaderMaterial({uniforms:u,vertexColors:true,vertexShader:'varying vec3 n,c,p;void main(){n=normal;c=color;p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'precision highp float;varying vec3 n,c,p;uniform float uA;'+N+'void main(){vec3 k=c;float l=max(dot(normalize(n),normalize(MOON)),0.);float up=max(n.y,0.);float lamp=0.;for(int i=0;i<10;i++){float x=-95.+float(i)*26.;for(int s=0;s<2;s++){vec3 q=vec3(x,15.,s==0?-27.:27.)-p;float d=length(q);lamp+=max(dot(normalize(n),q/d),0.)*26./(d*d+40.);}}float ho=max(n.x,0.)*step(p.x,-105.)*smoothstep(55.,12.,p.y);vec3 o=k*(vec3(.05,.07,.10)+vec3(.55,.72,.95)*l*.75+vec3(1.,.70,.38)*(lamp*1.5+ho*.55)*uA);gl_FragColor=vec4(o*mix(.30,1.,uA),1.);}'})));
  const p=new T.Points(V.wg,new T.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:'attribute vec2 s;uniform float uPx,uA;varying float b;void main(){b=s.y*uA;vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;gl_Position.z-=.0004*gl_Position.w;gl_PointSize=clamp(s.x*uPx*projectionMatrix[1][1]/-m.z*1.6,1.2,22.);}',fragmentShader:'precision highp float;varying float b;void main(){float r=length(gl_PointCoord*2.-1.);gl_FragColor=vec4(vec3(1.7,1.12,.55)*b*(1.-smoothstep(.15,1.,r)),1.);}'}));p.frustumCulled=false;g.add(p);
  const col=i%2,row=Math.floor(i/2);g.position.set((i%2?-120:60)-row*30,0,-i*165);g.u=u;sc.add(g);L.push(g)}
 return{sc,U,set(n,t){U.uTime.value=t;L.forEach((g,i)=>{const a=Math.min(1,Math.max(0,n-i));g.u.uA.value=a;g.position.y=Math.sin(t*.4+i)*.5;U.uL.value[i].set(g.position.x-60,g.position.z,a,0)})}}}
