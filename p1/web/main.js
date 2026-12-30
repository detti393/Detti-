import * as THREE from 'three';
import {RoomEnvironment} from 'x/environments/RoomEnvironment.js';
import {M,RB,SP,CY,V,mat,drill,kombi,tornado,dick,mega,mueller} from './chars.js';
const {T,S}=await(await fetch('tl.json')).json();
await document.fonts.load('80px Anton');
const W=1080,H=1920,Q=+(new URLSearchParams(location.search).get('q')||1);
const R=new THREE.WebGLRenderer({canvas:document.getElementById('g'),antialias:true,preserveDrawingBuffer:true});
R.setPixelRatio(1);R.setSize(W*Q,H*Q,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
const X=new THREE.Scene(),cam=new THREE.PerspectiveCamera(42,W/H,.1,300);
X.environment=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
const hemi=new THREE.HemisphereLight('#cfe0ff','#6b5040',.7);X.add(hemi);
const sun=new THREE.DirectionalLight('#ffd9a0',2.6);sun.position.set(8,14,12);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-13,right:13,top:13,bottom:-13,far:60});sun.shadow.bias=-.0008;sun.shadow.normalBias=.03;X.add(sun);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const back=x=>{x=cl(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2};
const rnd=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};
const noi=(t,i)=>Math.sin(t*37+i*9)*.6+Math.sin(t*61+i*4.2)*.4;
// sky
const skyM=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{m:{value:0},t:{value:0},p:{value:0},a:{value:new THREE.Color('#2b2a78')},b:{value:new THREE.Color('#ff9a4d')}},
 vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`varying vec3 d;uniform float m,t,p;uniform vec3 a,b;void main(){vec3 n=normalize(d);vec3 c=mix(b,a,smoothstep(-.02,.55,n.y));c=mix(c,vec3(1.,.55,.5),.35*exp(-pow((n.y-.12)*9.,2.)));
 if(m>.5){float g=atan(n.y-.12,n.x)*14.+t*1.6;float r=length(vec2(n.x,n.y-.12));float k=smoothstep(-.06,.06,sin(g));vec3 u=mix(vec3(.16,.0,.28),vec3(.62,.02,.22),k);c=mix(vec3(1.,.72,.12)*(1.+p),u,smoothstep(.0,.42+p*.25,r));}
 gl_FragColor=vec4(c,1.);}`});
const sky=new THREE.Mesh(new THREE.SphereGeometry(150,32,24),skyM);X.add(sky);
// street
const st=new THREE.Group();X.add(st);
M(new THREE.PlaneGeometry(120,14),mat('#4a4c58',{roughness:.95}),st,[0,0,2],[-Math.PI/2,0,0],[1,1,1],false);
M(new THREE.PlaneGeometry(200,80),mat('#5e9a48',{roughness:1}),st,[0,-.03,-20],[-Math.PI/2,0,0],[1,1,1],false);
M(RB(120,.24,2.4,.08),mat('#a9a7ae',{roughness:.9}),st,[0,.05,-6.1]);
for(let i=-14;i<15;i++)M(new THREE.PlaneGeometry(1.8,.18),mat('#f2efe6',{roughness:.9}),st,[i*4,.012,3.2],[-Math.PI/2,0,0],[1,1,1],false);
const houses=[],wins=[];['#f3d08a','#e79c86','#a9cfc0','#f4ead2','#b8b4e0','#eec07a','#d9e2a8'].forEach((c,i)=>{const h=new THREE.Group();h.position.set((i-3)*5.4,0,-10.5);st.add(h);houses.push(h);
 M(RB(5,5.4,5,.06),mat(c,{roughness:.9}),h,[0,2.7,0]);
 const sh=new THREE.Shape([[-3,0],[0,3.1],[3,0]].map(p=>new THREE.Vector2(...p)));M(new THREE.ExtrudeGeometry(sh,{depth:5.6,bevelEnabled:false}),mat('#a8412e',{roughness:.85}),h,[0,5.3,-2.8]);
 const tri=new THREE.Shape([[-2.4,0],[0,2.5],[2.4,0]].map(p=>new THREE.Vector2(...p)));M(new THREE.ExtrudeGeometry(tri,{depth:.05,bevelEnabled:false}),mat(c,{roughness:.9}),h,[0,5.32,2.8],[0,0,0],[1,1,1],false);
 M(RB(.7,1.7,.7,.04),'#8a4a3a',h,[1.5,7.5,-.5]);
 [[-1.4,3.9],[1.4,3.9],[0,6.3],[-1.5,1.6]].forEach(([x,y],j)=>{const z=y>6?2.86:2.52;M(RB(1.25,1.35,.12,.04),'#ffffff',h,[x,y,z]);const m=new THREE.MeshStandardMaterial({color:'#2a3a55',roughness:.1,emissive:'#ffcf5a',emissiveIntensity:0});M(new THREE.PlaneGeometry(1,1.1),m,h,[x,y,z+.07],[0,0,0],[1,1,1],false);M(RB(.07,1.1,.05,.02),'#ffffff',h,[x,y,z+.09],[0,0,0],[1,1,1],false);wins.push([m,rnd(i*7+j)])});
 M(RB(1.2,2.3,.14,.05),['#2f6b4a','#7a2f2f','#304f86'][i%3],h,[1.3,1.2,2.54]);M(SP(.07),'#e8c33a',h,[.9,1.2,2.66]);
 for(const x of[-2.2,-1.1])M(SP(.6),mat('#3f7f38',{roughness:1}),h,[x,.4,3.1],[0,0,0],[1.1,.9,.8])});
const sunB=new THREE.Mesh(SP(7),new THREE.MeshBasicMaterial({color:'#ffd77a',toneMapped:false}));sunB.position.set(-22,16,-90);X.add(sunB);
// parkplatz sign
const sign=new THREE.Group();st.add(sign);{const cv=document.createElement('canvas');cv.width=cv.height=256;const g=cv.getContext('2d');g.fillStyle='#1557c0';g.fillRect(0,0,256,256);g.strokeStyle='#fff';g.lineWidth=12;g.strokeRect(12,12,232,232);g.fillStyle='#fff';g.font='bold 210px "DejaVu Sans"';g.textAlign='center';g.fillText('P',132,205);const x=new THREE.CanvasTexture(cv);x.colorSpace=THREE.SRGBColorSpace;M(CY(.07,.07,3),'#b9bec8',sign,[0,1.5,0]);M(RB(1.3,1.3,.08,.04),'#1557c0',sign,[0,3.2,0]);M(new THREE.PlaneGeometry(1.2,1.2),new THREE.MeshBasicMaterial({map:x}),sign,[0,3.2,.06],[0,0,0],[1,1,1],false)}
// fusion floor
const ff=M(new THREE.CircleGeometry(40,48),mat('#2a0f3d',{roughness:.35,metalness:.4}),X,[0,0,0],[-Math.PI/2,0,0],[1,1,1],false);
const C={dr:drill(),ko:kombi(),to:tornado(),di:dick(),me:mega(),mu:mueller()};for(const k in C)X.add(C[k]);
// particles
const debris=[],puffs=[];for(let i=0;i<46;i++)debris.push(M(new THREE.DodecahedronGeometry(.13+rnd(i)*.17,0),i%3?'#6b6d78':'#c96a43',X));
for(let i=0;i<30;i++){puffs.push(M(SP(.5),new THREE.MeshStandardMaterial({color:'#f3ece4',roughness:1,transparent:true}),X,[0,0,0],[0,0,0],[1,1,1],false));puffs[i].castShadow=false}
const rings=[0,1,2].map(()=>M(new THREE.TorusGeometry(1,.06,8,64),new THREE.MeshBasicMaterial({color:'#fff',transparent:true}),X,[0,0,0],[0,0,0],[1,1,1],false));rings.forEach(r=>r.castShadow=false);
const orb=new THREE.Mesh(SP(1),new THREE.MeshBasicMaterial({color:'#fff6c8',toneMapped:false}));X.add(orb);
function spray(o,t,rate=1,pw=1){debris.forEach((d,i)=>{const L=.55+rnd(i+9)*.35,u=((t*rate+rnd(i+50)*L)%L),a=rnd(i+20)*6.28,v=(1.5+rnd(i+30)*3)*pw;d.visible=true;d.position.set(o.x+Math.cos(a)*v*u,Math.max(.1,o.y+(4+rnd(i+40)*4)*pw*u-11*u*u),o.z+Math.sin(a)*v*u);d.rotation.set(t*9+i,t*7,i)})}
function burst(o,u,size=1,n=30){if(u<0||u>1)return;puffs.forEach((p,i)=>{if(i>=n)return;const a=i/n*6.283+rnd(i),r=(1+ (1-(1-u)**3)*(2.2+rnd(i)*2))*size;p.visible=true;p.position.set(o.x+Math.cos(a)*r,o.y+.3*size+u*rnd(i+3)*1.6*size,o.z+Math.sin(a)*r*.8);p.scale.setScalar(size*(.6+rnd(i+5)*.7)*(1-u)*1.5+.001);if(u>.8)p.visible=false})}
function ring(i,o,u,s,rx=0,ry=0){const r=rings[i];if(u<0||u>1)return;r.visible=true;r.position.copy(o);r.rotation.set(rx,ry,0);r.scale.setScalar(.3+(1-(1-u)**2)*s);r.material.opacity=1-u}
function pose(c,x,y,z,ry=0,s=1){c.visible=true;c.position.set(x,y,z);c.rotation.set(0,ry,0);c.scale.setScalar(s);c.body.rotation.set(0,0,0);c.body.scale.set(1,1,1);if(c.by===undefined)c.by=c.body.position.y;c.body.position.y=c.by;c.arms.forEach(a=>a.rotation.set(0,0,0));c.legs.forEach(l=>l.rotation.set(0,0,0));if(c.mouth)c.mouth.scale.y=c===C.me?1.5:1;if(c.fl)c.fl.forEach(f=>f.visible=false);return c}
const walk=(c,t,sp=9,am=.6)=>{c.legs.forEach((l,i)=>l.rotation.x=Math.sin(t*sp+((i%2)^(i>1))*Math.PI)*am);c.body.position.y=c.by+Math.abs(Math.sin(t*sp))*.12;c.body.rotation.z=Math.sin(t*sp)*.05;c.arms.forEach((a,i)=>a.rotation.x=Math.sin(t*sp+i*Math.PI)*.5)};
const squash=(c,k)=>{c.scale.y*=1-k;c.scale.x*=1+k*.6;c.scale.z*=1+k*.4};
const drop=(c,u,h=9)=>{// u seconds since start; lands at .28
 if(u<.28)c.position.y=h*(1-(u/.28)**2);else squash(c,.42*Math.exp(-(u-.28)*9)*Math.cos((u-.28)*22))};
let shake=0,look;const CAM=(x,y,z,lx,ly,lz,f=42)=>{cam.position.set(x,y,z);look=V(lx,ly,lz);cam.fov=f};
const talk=(c,t,b=1)=>{c.mouth.scale.y*=.65+.75*Math.abs(Math.sin(t*17)*Math.sin(t*7.3+1))*b};

function scene3d(t){
 for(const k in C)C[k].visible=false;[...debris,...puffs,...rings].forEach(o=>o.visible=false);orb.visible=false;ff.visible=false;st.visible=true;sunB.visible=true;sign.visible=false;
 skyM.uniforms.m.value=0;skyM.uniforms.t.value=t;skyM.uniforms.p.value=0;sun.intensity=2.6;sun.color.set('#ffd9a0');shake=0;let roll=0;
 houses.forEach((h,i)=>{h.scale.set(1,1,1);h.rotation.z=0;h.position.y=0});let lit=.0;
 const {dr,ko,to,di,me,mu}=C;const j=(a)=>houses.forEach((h,i)=>{h.rotation.z=noi(t,i)*a;h.position.y=Math.abs(noi(t,i+3))*a*3});
 if(t<S.A2){ // drill hero
  const u=t;pose(dr,noi(t,1)*.05,0,noi(t,2)*.05,.42);dr.body.rotation.z=noi(t,4)*.05;dr.bit.rotation.z=t*40;dr.eyes.set(noi(t*.4,1)*.35,.05,-.25,.45);talk(dr,t);dr.arms[0].rotation.z=-.4+noi(t,1)*.3;dr.arms[1].rotation.z=.4+noi(t,2)*.3;
  const k=ss(0,.75,u);CAM(mix(1.5,1.1,k),mix(2.6,2.5,k),mix(6,10.3,k),.25,mix(2.3,1.95,k),.6);shake=.09;j(.012)
 }else if(t<S.B){const u=t-S.A2;pose(dr,-.6,0,-.5,.95);const h=.12*Math.abs(Math.sin(t*30));dr.position.y=.45+h;dr.body.rotation.x=.72;dr.bit.rotation.z=t*45;dr.eyes.set(.3,.2+noi(t,3)*.1,-.1,.55);talk(dr,t);dr.legs.forEach((l,i)=>l.rotation.x=.5+noi(t,i)*.2);
  spray(V(1.25,.1,.9),t,1.25,1.0);burst(V(1.2,0,.8),(t*2.2)%1,.35,14);CAM(mix(3.4,2.6,u/2),mix(1.4,2.4,u/2),mix(10.5,11.5,u/2),.3,2.7,-1.5);shake=.075;j(.022);lit=cl(u/1.5)
 }else if(t<S.B2){const u=t-S.B;pose(ko,-.1,0,-.3,.5,.9);drop(ko,u);ko.eyes.set(-.2,0,.12,.15);talk(ko,t,u>.3?1:0);ko.arms[0].rotation.z=-.5-.3*Math.sin(t*9);ko.arms[1].rotation.z=.5+.3*Math.sin(t*9);burst(V(0,0,0),(u-.26)/.7,1.1);
  CAM(1.2,2.1,mix(12.2,11,u),0,1.75,.4);shake=.35*Math.exp(-Math.max(0,u-.28)*7)*(u>.27)
 }else if(t<S.C){const u=t-S.B2;const a=u*2.5+.3;pose(ko,Math.sin(a)*1.3,0,Math.cos(a)*1.6-1.5,a+2.0,.85);ko.body.position.y=.35;ko.body.rotation.z=.12;ko.legs.forEach(l=>{l.scale.setScalar(.01)});ko.wheels.forEach(w=>w.rotation.x=t*30);ko.eyes.set(.3*Math.sin(t*5),0,-.2,.5);talk(ko,t);
  puffs.forEach((p,i)=>{const age=(u*1.3+i/30)%1,ta=a-age*1.0;p.visible=u>age*.75;p.position.set(Math.sin(ta)*1.7-Math.cos(ta)*1.3*0+ (rnd(i)-.5),.3+age*1.2,Math.cos(ta)*2-1+(rnd(i+4)-.5));p.scale.setScalar(.5+age*1.3);p.material.opacity=.75*(1-age)});
  CAM(Math.sin(u*.3)*2,5.2,12.8,0,1.4,-.8);roll=Math.sin(u*2)*.04;shake=.03;lit=1
 }else if(t<S.C2){const u=t-S.C;pose(to,0,0,-.3,.6);drop(to,u,11);to.eyes.set(-.25,0,-.12,.5);talk(to,t,u>.3?1:0);to.wings.forEach((w,i)=>w.rotation.y=(i?1:-1)*mix(.9,0,back((u-.4)/.4)));to.arms.forEach((a,i)=>a.rotation.z=(i?1:-1)*(.4+.2*Math.sin(t*11)));burst(V(0,0,0),(u-.26)/.7,1.2);
  CAM(1.4,2.0,mix(12.8,11.6,u),.2,2.3,.4);shake=.35*Math.exp(-Math.max(0,u-.28)*7)*(u>.27);lit=1
 }else if(t<S.D){const u=t-S.C2,L=S.D-S.C2;const k=u<L*.5?0:1,v=k?(u-L*.5)/(L*.5):u/(L*.5);pose(to,0,0,0);to.fl.forEach(f=>{f.visible=true;f.scale.set(1,1+.3*noi(t,1),1)});to.wings.forEach((w,i)=>w.rotation.y=(i?1:-1)*.75);to.legs.forEach(l=>l.rotation.x=1.2);
  if(!k){to.position.set(mix(-6,5.5,v),1.0+Math.sin(v*3)*.7,-3);to.rotation.y=Math.PI/2-.45;to.rotation.z=.0;to.body.rotation.z=-.35;to.eyes.set(.5,0,-.15,.5);CAM(0,2.2,12.5,0,3.6,-5);j(.012+.03*v);shake=.03+.05*v}
  else{const q=1-(1-cl(v*1.25))**2;to.position.set(mix(-1.6,.1,q),mix(6,-.55,q),mix(-24,1.6,q));to.rotation.y=.12*(1-q);to.body.rotation.z=(1-q)*1.2;to.eyes.set(0,0,-.3,.6);CAM(0,2.1,12.5,0,3.3,-4);j(.05);shake=.12;ring(0,V(0,3.5,-3),(v*1.6)%1,9);ring(1,V(0,3.5,-3),(v*1.6+.5)%1,9)}
  talk(to,t);lit=1
 }else if(t<S.D2){const u=t-S.D;pose(di,0,0,-3,.38);walk(di,t,6.5,.35);di.position.z=mix(-5.5,-2.2,cl(u/1.8));di.body.scale.set(1+.04*Math.sin(t*13),1-.05*Math.sin(t*13),1);di.eyes.set(-.15,-.25,.25,-.1);talk(di,t);di.arms.forEach((a,i)=>a.rotation.z=(i?1:-1)*.35);
  CAM(1.6,.75,12.8,.2,3.7,-1,46);shake=.13*Math.abs(Math.cos(t*6.5))**8;j(.02*Math.abs(Math.cos(t*6.5))**4);lit=1
 }else if(t<S.E){const u=t-S.D2;sign.visible=true;sign.position.set(2.9,0,-1.5);const f=cl(u/.4),y=u<.4?8*(1-f*f):0;pose(di,-.4,y-1.55*ss(.38,.5,u),-9,.3);if(u>=.4){squash(di,.25*Math.exp(-(u-.4)*6)*Math.cos((u-.4)*17));di.legs.forEach(l=>l.rotation.x=-1.4);houses.forEach((h,i)=>{if(Math.abs(i-3)<2)h.scale.y=.18;else h.rotation.z=noi(t,i)*.03*Math.exp(-(u-.4)*3)});burst(V(-.3,0,-5.6),(u-.38)/1.1,1.35);spray(V(0,.5,-5.8),Math.min(u-.4,.5),1,u<1?1.4:0);if(u>1)debris.forEach(d=>d.visible=false);sign.rotation.z=-.5*back((u-.4)/.3)}
  di.eyes.set(.25*Math.sin(t*2.5),-.1,.32,-.35);talk(di,t);di.arms.forEach((a,i)=>a.rotation.z=(i?1:-1)*.7*ss(.6,.9,u));CAM(.6,2.6,mix(12.5,11.5,u/2),0,3.7,-5,46);shake=.5*Math.exp(-Math.max(0,u-.4)*5)*(u>.39);lit=1
 }else if(t<S.F){const u=t-S.E,e2=S.E2-S.E,v=cl((u-e2)/(S.F-S.E2));skyM.uniforms.m.value=1;skyM.uniforms.p.value=v*1.5;st.visible=false;sunB.visible=false;ff.visible=true;sun.color.set('#ffe0ff');
  const L=[[dr,.72,0],[ko,.52,1],[to,.5,2],[di,.33,3]];L.forEach(([c,s,i])=>{const a=i*Math.PI/2+.75+u*.5+v*v*16,r=mix(2.35,.0,ss(.25,.85,v)),y=v**2*3+Math.sin(v*9+i)*.4*v;pose(c,Math.sin(a)*r,y,Math.cos(a)*r,a+Math.PI,s*(1-.75*ss(.4,.9,v)));if(!v){walk(c,t,8,.25);c.rotation.y+=Math.sin(t*5+i)*.12}else{c.rotation.x=v*7;c.rotation.z=v*5}c.eyes.set(0,0,-.2,.55)});if(dr.bit)dr.bit.rotation.z=t*25;
  orb.visible=v>.25;orb.position.set(0,3.4,0);orb.scale.setScalar(.2+2.4*ss(.3,.95,v)*(1+.08*noi(t,1)));ring(0,orb.position,v>.3?(t*2.2)%1:2,6,1.2,t);ring(1,orb.position,v>.3?(t*2.2+.4)%1:2,6,1.2,t+1.5);
  CAM(Math.sin(u*.4)*3,mix(4.6,3.2,v),mix(14.5,12.5,v),0,mix(1.9,3.2,v),0);shake=.02+.16*v
 }else if(t<S.G){skyM.uniforms.m.value=1;st.visible=false;sunB.visible=false;ff.visible=true;sun.color.set('#fff0ff');const b=(t*142/60)%1,pu=Math.exp(-b*5);skyM.uniforms.p.value=pu*.6;
  pose(me,0,0,-3,0);me.bit.rotation.z=t*30;me.wheels.forEach(w=>w.rotation.x=t*14);me.eyes.set(0,-.1,-.3,.6);me.body.scale.setScalar(1+.045*pu);talk(me,t);me.arms.forEach((a,i)=>a.rotation.z=(i?1:-1)*(.5+.3*Math.sin(t*15)));
  const F=k=>t>=T[k][0]-.05;
  if(F('f4')){const u=t-T.f4[0];if(u<1.6){me.rotation.y=.45-.2*u;CAM(1,1.4,15.2-u,0,3.9,-1,46)}else{const v=u-1.6;me.rotation.y=.35*Math.sin(v*3.6);me.position.z=-3+v*.7;walk(me,t,7.4,.5);CAM(.0,1.2,15.2,0,3.9,-1,46)}}
  else if(F('f3')){me.rotation.y=2.55;const u=t-T.f3[0];CAM(2.6,7.6,9.6-u,0,4.2,-3)}
  else if(F('f2')){me.rotation.y=1.0;const u=t-T.f2[0];CAM(3.4,1.5,6.8-u*.8,1.4,2.2,-2)}
  else{me.rotation.y=.5;const u=t-S.F;CAM(1.6,3,8.6-u,.9,3.4,0)}
  shake=.05+.13*pu;ring(0,V(0,.1,-3),b,11,Math.PI/2)
 }else if(t<S.G2){const u=t-S.G;pose(mu,0,0,mix(-2.6,.4,u/1.3),0);walk(mu,t,7.5,.55);mu.body.position.y=0;CAM(.9,.45,3.9,0,.25,.3,40);sign.visible=false;lit=1
 }else if(t<S.H){const u=t-S.G2;pose(mu,0,0,0,mix(.9,.12,back(u/.5)));mu.body.position.y=0;mu.eyes.set(0,.05,.3-.25*ss(.7,1.1,u),.45);mu.head.rotation.x=0;mu.arms.forEach((a,i)=>{a.rotation.z=(i?1:-1)*-.5});mu.mouth.scale.y=.4;CAM(.4,1.5,mix(8.6,7,u/1.6),0,2.35,0);lit=1
 }else if(t<S.H2){const u=t-S.H;pose(mu,0,0,0,.05);mu.body.position.y=0;mu.eyes.set(0,0,-.5,.7);mu.head.rotation.x=-.12;mu.head.position.x=noi(t,2)*.05;mu.mouth.scale.set(1.7,3.4+noi(t,1)*.5,1.2);mu.arms.forEach((a,i)=>a.rotation.z=(i?1:-1)*(.9+noi(t,i)*.1));CAM(0,2.7,mix(5.8,4.5,ss(0,.3,u)),0,2.75,0);shake=.12*Math.exp(-Math.max(0,u-.9)*6);[0,1,2].forEach(i=>ring(i,V(0,2.7,.2),(u*1.7+i/3)%1,5));j(.03);lit=1
 }else{mu.mouth.scale.set(1,1,1);mu.head.position.x=0;const u=t-S.H2,wake=t>S.END-.5;const L=[[dr,-1.5,2.2,.62,.3],[ko,1.35,2.2,.52,-.3],[to,-1.45,-1.8,.6,.25],[di,1.5,-2.6,.46,-.25]];
  L.forEach(([c,x,z,s,r],i)=>{pose(c,x,0,z,r,s*(1+.5*Math.exp(-u*14)));c.scale.y*=1-.06*Math.sin(t*3+i);c.body.rotation.x=.1;c.eyes.set(Math.sin(t*1.6)>0?.35:-.35,-.45,.35,-.55);c.mouth.scale.y=.35;c.arms.forEach((a,k)=>a.rotation.z=(k?1:-1)*-.5)});
  if(t>T.i1[0]){dr.eyes.set(.1,.1,0,.45);dr.mouth.scale.y=1;dr.eyes.l[1].rotation.x=(t>T.i1[0]+.35&&t<T.i1[0]+.8)?1.5:0}
  if(wake){dr.bit.rotation.z=t*40;dr.eyes.set(0,0,-.3,.55);dr.position.x+=noi(t,1)*.06;shake=.05;const k=ss(S.END-.42,S.END,t);CAM(mix(0,-1.2,k),mix(4.4,2,k),mix(14,6.6,k),mix(0,-1.35,k),mix(1.7,1.35,k),mix(0,2.4,k))}else CAM(0,4.4,14-.0*u,0,1.7,0);lit=.5
 }
 if(!(t>=S.B2&&t<S.C)){ko.legs.forEach(l=>l.scale.setScalar(1));puffs.forEach(p=>p.material.opacity=.92)}
 wins.forEach(([m,r])=>m.emissiveIntensity=lit>r?1.3:0);
 cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.position.x+=noi(t,11)*shake;cam.position.y+=noi(t,17)*shake;look.x+=noi(t,5)*shake*.5;look.y+=noi(t,7)*shake*.5;cam.lookAt(look);cam.updateProjectionMatrix();sky.position.copy(cam.position);R.render(X,cam)}

// overlay
const o=document.getElementById('o').getContext('2d');
function txt(s,x,y,size,fill='#fff',{rot=0,sc=1,lw=.2,al=1,stroke='#0b0710'}={}){o.save();o.globalAlpha=al;o.translate(x,y);o.rotate(rot);o.scale(sc,sc);o.font=`${size}px Anton,"Noto Color Emoji"`;o.textAlign='center';o.textBaseline='middle';o.lineJoin='round';o.lineWidth=size*lw;o.strokeStyle=stroke;o.shadowColor='rgba(0,0,0,.55)';o.shadowOffsetY=size*.07;o.strokeText(s,0,0);o.shadowColor='transparent';o.fillStyle=fill;o.fillText(s,0,0);o.restore()}
const fit=(s,max,w)=>{o.font=`${max}px Anton`;return Math.min(max,max*w/o.measureText(s).width)};
function name(k,n,a,b,col){const u=(window.t-T[k][0])/.22+(k==='a1'?2.6:.4);const s1=fit(a,190,900),s2=fit(b,190,900);txt(a,W/2,300,s1,'#fff',{sc:mix(2,1,back(u)),rot:-.05,al:cl(u*2)});txt(b,W/2,300+(s1+s2)*.58,s2,col,{sc:mix(2,1,back(u-1.6)),rot:-.05,al:cl((u-1.6)*2)});
 o.save();o.translate(120,150);o.rotate(-.1);o.restore()}
const CAP={a2:[['BOHRT','AM','SONNTAG!'],['UM','6 UHR','MORGENS!']],b2:[['400.000','KILOMETER'],['UND','IMMER','NOCH','TÜV!']],c2:[['BRAUCHT','KEINEN','WECKER.'],['ER','IST','DER','WECKER!']],d2:[['ZWEI','STOCKWERKE.'],['NULL','PARKPLÄTZE!']],e1:[['KÄMPFEN','SIE?'],['NEIN.']],e2:[['SIE','FUSIONIEREN!']],g1:[['NUR','EINER'],['KANN','SIE','STOPPEN']],g2:[['HERR','MÜLLER'],['VON','NEBENAN']],i1:[['BIS','NÄCHSTEN'],['SONNTAG 😈']]};
function caps(t){for(const k in CAP){const[a,d]=T[k];if(t<a-.03||t>a+d+.22)continue;const ls=CAP[k],ws=ls.flat(),tot=ws.reduce((s,w)=>s+w.length+1.5,0);let c=0,cur=0;const u=cl((t-a)/d,0,.999)*tot;ws.forEach((w,i)=>{if(u>=c)cur=i;c+=w.length+1.5});let i0=0;for(const l of ls){if(cur<i0+l.length){const sz=fit(l.join(' '),128,860);o.font=`${sz}px Anton,"Noto Color Emoji"`;const sp=sz*.36,wd=l.map(w=>o.measureText(w).width),full=wd.reduce((x,y)=>x+y,0)+sp*(l.length-1);let x=W/2-full/2;l.forEach((w,j)=>{const on=i0+j===cur;txt(w,x+wd[j]/2,1500,sz,on?'#ffe23d':'#fff',{sc:on?1.1:1});x+=wd[j]+sp});return}i0+=l.length}}}
function bar(lbl,val,u,col){const x=150,y=705,w=640;o.save();o.globalAlpha=cl(u*5);o.fillStyle='rgba(10,6,18,.82)';o.beginPath();o.roundRect(x-20,y-50,w+40,118,26);o.fill();o.font='46px Anton';o.fillStyle='#fff';o.textBaseline='middle';o.textAlign='left';o.fillText(lbl,x+6,y-16);o.textAlign='right';o.fillStyle=col;o.fillText(val,x+w-6,y-16);o.fillStyle='#ffffff33';o.beginPath();o.roundRect(x+4,y+22,w-8,26,13);o.fill();o.fillStyle=col;o.beginPath();o.roundRect(x+4,y+22,(w-8)*Math.max(.05,ss(0,.6,u)),26,13);o.fill();o.restore()}
const emo=(e,x,y,s,r=0,al=1)=>{o.save();o.globalAlpha=al;o.translate(x,y);o.rotate(r);o.font=`${s}px "Noto Color Emoji"`;o.textAlign='center';o.textBaseline='middle';o.fillText(e,0,0);o.restore()};
function flash(at,d=.18,c='255,255,255'){const u=window.t-at;if(u>=0&&u<d){o.fillStyle=`rgba(${c},${(1-u/d)*.9})`;o.fillRect(0,0,W,H)}}
function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,700,W/2,H/2,1250);v.addColorStop(0,'rgba(10,0,20,0)');v.addColorStop(1,'rgba(10,0,20,.5)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t<S.B)name('a1',1,'HILTINO','BOHRINO','#ff3b30');else if(t<S.C)name('b1',2,'PASSATINO','KOMBINO','#5fb8ff');else if(t<S.D)name('c1',3,'TORNADELLO','DÜSELLO','#ffa42b');else if(t<S.E)name('d1',4,'A380-INO','DICKERINO','#c58bff');
 if(t>S.A2&&t<S.B)bar('LÄRM','127 dB',t-S.A2,'#ff3b30');
 if(t>S.B2&&t<S.C){const u=t-S.B2;bar('KM-STAND',Math.round(400000*ss(0,1,u)).toLocaleString('de-DE'),u,'#5fb8ff');const q=t-(T.b2[0]+T.b2[1]*.8);if(q>0)txt('✔ TÜV',790,1140,150,'#4dff7c',{rot:-.22,sc:mix(2.6,1,back(q/.18))})}
 if(t>S.C2&&t<S.D){bar('TEMPO','MACH 2,2',t-S.C2,'#ffa42b');const m=S.C2+(S.D-S.C2)*.5;if(t>m){const u=t-m;emo('⏰',820-u*60,1130-u*260,190,u*9)}}
 if(t>S.D2&&t<S.E)bar('GEWICHT','JA.',t-S.D2,'#c58bff');
 if(t>=S.F&&t<S.G){const L=[['f1','HILTI','#ff3b30'],['f2','PASSAT','#5fb8ff'],['f3','TORNADO','#ffa42b'],['f4','A380','#c58bff']];const n=L.filter(l=>t>=T[l[0]][0]-.05);const last=n[n.length-1];if(last){const u=t-T[last[0]][0]+.05;if(last[0]!=='f4'||u<1.35)txt(last[1],W/2,1400,fit(last[1],300,880),last[2],{sc:mix(1.8,1,back(u/.16)),rot:(n.length%2?-.05:.05)});
   else{const w=u-1.35,p=1+.06*Math.exp(-((t*142/60)%1)*5);txt('HILTIPASSATORNADO',W/2,330,fit('HILTIPASSATORNADO',200,930),'#ffe23d',{sc:p*mix(1.8,1,back(w/.18))});txt('A380-INO',W/2,500,190,'#ff3b30',{sc:p*mix(1.8,1,back(w/.18-1))})}}
  L.forEach(l=>flash(T[l[0]][0]-.05,.12))}
 if(t>=S.H&&t<S.H2){const u=t-S.H;txt('RUHEZEIT!',W/2+noi(t,1)*9,1430+noi(t,2)*9,fit('RUHEZEIT!',330,930),'#ff2d2d',{sc:mix(2,1,back(u/.15)),stroke:'#fff',lw:.13})}
 if(t>=S.H2){const u=t-S.H2;const k=back(u/.3-.6);txt('WELCHER BIST DU?',W/2,330,fit('WELCHER BIST DU?',160,900),'#fff',{sc:Math.max(.01,k)});txt('👇 KOMMENTIER 1–4',W/2,475,88,'#ffe23d',{sc:Math.max(.01,back(u/.3-1.2))});
  if(t<S.END-.42)[['1',190,975],['2',975,1050],['3',345,700],['4',745,665]].forEach(([n,x,y],i)=>{const q=Math.max(.01,back((u-.3-i*.13)/.2));o.save();o.translate(x,y);o.scale(q,q);o.fillStyle=['#ff3b30','#2f8fe0','#ff9416','#9a4dff'][i];o.strokeStyle='#fff';o.lineWidth=8;o.beginPath();o.arc(0,0,48,0,7);o.fill();o.stroke();o.restore();txt(n,x,y,62,'#fff',{sc:q,lw:.1})})}
 caps(t);[S.B,S.C,S.D].forEach(x=>flash(x,.12));flash(S.F-.12,.45);flash(S.H,.1);flash(S.H2,.1);
 const w=ss(S.F-.35,S.F-.12,t);if(t<S.F-.11&&w>0){o.fillStyle=`rgba(255,255,255,${w*.9})`;o.fillRect(0,0,W,H)}
}
window.draw=t=>{window.t=t;scene3d(t);overlay(t)};window.S=S;window.TT=T;window.ready=1;
