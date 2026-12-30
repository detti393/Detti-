import * as THREE from 'three';
import {RoundedBoxGeometry} from 'x/geometries/RoundedBoxGeometry.js';
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const cache={};
export const mat=(c,o={})=>{const k=c+JSON.stringify(o);return cache[k]??=new THREE.MeshStandardMaterial({color:c,roughness:.38,metalness:.05,...o})};
const ol=new THREE.ShaderMaterial({side:THREE.BackSide,vertexShader:`void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xyz+=n*.0032*min(-p.z,16.);gl_Position=projectionMatrix*p;}`,fragmentShader:`void main(){gl_FragColor=vec4(.05,.03,.06,1.);}`});
export function M(geo,m,parent,p=[0,0,0],r=[0,0,0],s=[1,1,1],line=true){
  const g=new THREE.Mesh(geo,typeof m==='string'?mat(m):m);g.position.set(...p);g.rotation.set(...r);g.scale.set(...s);g.castShadow=g.receiveShadow=true;
  if(line){const o=new THREE.Mesh(geo,ol);g.add(o)}parent.add(g);return g}
export const RB=(w,h,d,r=.15)=>new RoundedBoxGeometry(w,h,d,4,r);
export const SP=(r=1)=>new THREE.SphereGeometry(r,28,20);
export const CY=(a,b,h,n=28)=>new THREE.CylinderGeometry(a,b,h,n);
const G=()=>new THREE.Group();
function eyes(par,{x=.4,y=0,z=0,r=.35,lid='#c00',mood=0}){
  const E=G();E.position.set(0,y,z);par.add(E);E.p=[];E.l=[];E.b=[];
  for(const s of[-1,1]){const e=G();e.position.x=s*x;E.add(e);
    M(SP(r),mat('#ffffff',{roughness:.12}),e);
    const pv=G();e.add(pv);M(SP(r*.5),mat('#111111',{roughness:.05}),pv,[0,0,r*.66],[0,0,0],[1,1,.8],false);
    M(SP(r*.14),mat('#ffffff',{emissive:'#ffffff',emissiveIntensity:1}),pv,[r*.16,r*.2,r*1.02],[0,0,0],[1,1,.5],false);E.p.push(pv);
    const lp=G();e.add(lp);M(new THREE.SphereGeometry(r*1.07,24,12,0,7,0,Math.PI/2),lid,lp,[0,0,0],[-.35,0,0]);E.l.push(lp);
    const b=M(RB(r*1.7,r*.36,r*.36,r*.15),'#1b1016',e,[0,r*1.32,r*.55]);b.s=s;E.b.push(b)}
  E.set=(lx,ly,lid,brow)=>{E.p.forEach(p=>p.rotation.set(-ly,lx,0));E.l.forEach(l=>l.rotation.x=lid);E.b.forEach(b=>b.rotation.z=b.s*brow)};
  E.set(0,0,0,.3);return E}
function mouth(par,p,w,h,rx=0){const m=G();m.position.set(...p);m.rotation.x=rx;par.add(m);
  M(RB(w,h,.16,Math.min(h/2-.01,.075)),mat('#3a0713',{roughness:.7}),m);
  const n=Math.round(w/.2);for(let i=0;i<n;i++)M(RB(w/n*.82,h*.36,.1,.03),mat('#fff8e6',{roughness:.2}),m,[(i-(n-1)/2)*w/n*.94,h*.24,.08],[0,0,0],[1,1,1],false);
  M(SP(1),mat('#ff5a78'),m,[0,-h*.28,.05],[0,0,0],[w*.26,h*.18,.07],false);return m}
function tube(par,pts,r,c){return M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),16,r,10),c,par)}
function leg(par,x,y,z,len,skin,shoe,k=1){const g=G();g.position.set(x,y,z);par.add(g);tube(g,[V(0,.1,0),V(.03,-len*.5,.08),V(0,-len+.2*k,0)],.13*k,skin);
  M(CY(.17*k,.17*k,.22*k),'#ffffff',g,[0,-len+.3*k,0]);
  M(RB(.44*k,.3*k,.85*k,.13*k),shoe,g,[0,-len+.22*k,.16*k]);M(RB(.5*k,.13*k,.93*k,.06*k),'#ffffff',g,[0,-len+.07*k,.17*k]);return g}
function arm(par,s,x,y,z,skin,k=1){const g=G();g.position.set(s*x,y,z);par.add(g);tube(g,[V(0,0,0),V(s*.45*k,-.25*k,.1*k),V(s*.6*k,.1*k,.35*k)],.11*k,skin);
  const h=G();h.position.set(s*.62*k,.22*k,.42*k);g.add(h);M(SP(.24*k),'#ffffff',h);for(let i=-1;i<2;i++)M(SP(.1*k),'#ffffff',h,[i*.14*k,.22*k,.02],[0,0,-i*.3],[.85,1.5,.85]);M(SP(.1*k),'#ffffff',h,[-s*.24*k,.02,.05],[0,0,s*.9],[.8,1.4,.8]);return g}
export function bit(par,len,r){const b=G();par.add(b);const st=mat('#c9ced8',{metalness:.85,roughness:.25}),dk=mat('#6d7480',{metalness:.8,roughness:.3});
  M(CY(r*.62,r*.62,len),st,b,[0,0,len/2],[Math.PI/2,0,0]);
  for(const o of[0,Math.PI]){const p=[];for(let i=0;i<=60;i++){const a=i/60*Math.PI*7+o;p.push(V(Math.cos(a)*r*.7,Math.sin(a)*r*.7,i/60*len))}M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p),120,r*.27,6),dk,b)}
  M(new THREE.ConeGeometry(r,r*1.7,4),mat('#ffb52e',{metalness:.6,roughness:.3}),b,[0,0,len+r*.7],[Math.PI/2,0,0]);return b}

export function drill(){const c=G(),b=G();c.add(b);c.body=b;const R='#e3161c';
  b.position.y=1.15;
  M(RB(1.35,1.45,2,.32),R,b,[0,.75,-.1]);M(RB(1.42,.5,1.5,.18),'#25262c',b,[0,.12,-.15]);
  for(const s of[-1,1])for(let i=0;i<4;i++)M(RB(.08,.42,.1,.03),'#5c0a0e',b,[s*.68,.85,-.75+i*.22],[.3,0,0],[1,1,1],false);
  tube(b,[V(0,1.2,-1),V(0,1.25,-1.65),V(0,.6,-1.85),V(0,.05,-1.6),V(0,.1,-.8)],.2,'#25262c');M(RB(.2,.35,.16,.05),'#ff8a1e',b,[0,.75,-1.6]);
  const nose=G();nose.position.set(0,.5,.85);b.add(nose);M(CY(.42,.52,.45),'#25262c',nose,[0,0,.2],[Math.PI/2,0,0]);M(CY(.28,.38,.4),'#4a4d57',nose,[0,0,.6],[Math.PI/2,0,0]);
  c.bit=bit(nose,1.7,.2);c.bit.position.z=.75;c.nose=nose;
  c.eyes=eyes(b,{x:.36,y:1.3,z:.72,r:.4,lid:'#a80d12'});
  c.mouth=mouth(b,[0,-.02,.86],.9,.36);
  c.arms=[-1,1].map(s=>arm(b,s,.66,.65,.1,'#25262c'));c.legs=[-1,1].map(s=>leg(c,s*.36,1.15,-.1,1.15,'#25262c','#ffd21f'));return c}

export function kombi(){const c=G(),b=G();c.add(b);c.body=b;b.position.y=1.05;const S=mat('#4d86c6',{metalness:.45,roughness:.25}),W=mat('#1a2634',{roughness:.06,metalness:.3});
  M(RB(2.1,.85,4.6,.28),S,b,[0,.55,0]);
  const sh=new THREE.Shape();sh.moveTo(-1.15,0);sh.lineTo(-.55,.78);sh.lineTo(1.9,.78);sh.lineTo(2.2,0);sh.closePath();
  M(new THREE.ExtrudeGeometry(sh,{depth:1.6,bevelEnabled:true,bevelSize:.09,bevelThickness:.09,bevelSegments:3}),W,b,[-.8,.95,0],[0,Math.PI/2,0]);
  M(RB(1.72,.14,2.55,.07),S,b,[0,1.82,-.68]);
  for(const s of[-1,1]){M(CY(.05,.05,2.3),mat('#dfe4ea',{metalness:.9,roughness:.2}),b,[s*.72,1.98,-.7],[Math.PI/2,0,0]);
    for(const z of[-.1,-1.2])M(RB(.1,.85,.12,.04),S,b,[s*.88,1.38,z],[0,0,s*.0]);
    M(RB(.3,.22,.18,.07),S,b,[s*1.18,1.15,.75]);
    M(RB(.05,.06,1.1,.02),'#dfe4ea',b,[s*1.05,.6,.2],[0,0,0],[1,1,1],false)}
  c.wheels=[];for(const s of[-1,1])for(const z of[-1.45,1.4]){const w=G();w.position.set(s*.98,.18,z);b.add(w);M(CY(.52,.52,.36),'#17181c',w,[0,0,0],[0,0,Math.PI/2]);M(CY(.3,.3,.4,6),mat('#d5dae2',{metalness:.8,roughness:.25}),w,[0,0,0],[0,0,Math.PI/2]);for(let i=0;i<5;i++)M(RB(.42,.08,.24,.02),'#5b616b',w,[0,Math.cos(i*1.257)*.15,Math.sin(i*1.257)*.15],[i*1.257,0,0],[1,1,1],false);c.wheels.push(w)}
  c.eyes=eyes(b,{x:.62,y:.98,z:2.1,r:.44,lid:'#3a6da8'});c.mouth=mouth(b,[0,.42,2.27],1.25,.42);
  const cv=document.createElement('canvas');cv.width=256;cv.height=64;const g=cv.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,256,64);g.fillStyle='#1c48b8';g.fillRect(0,0,28,64);g.fillStyle='#111';g.font='bold 50px "DejaVu Sans"';g.textAlign='center';g.fillText('KO·MBI1',140,50);const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;
  M(new THREE.PlaneGeometry(.95,.24),new THREE.MeshBasicMaterial({map:tx}),b,[0,.08,2.36],[0,0,0],[1,1,1],false);M(RB(1.05,.32,.08,.03),'#17181c',b,[0,.08,2.3]);
  c.arms=[-1,1].map(s=>arm(b,s,1.05,.75,1.5,'#3a6da8'));c.legs=[[-.55,1.0],[.55,1.0],[-.55,-1.3],[.55,-1.3]].map(([x,z])=>leg(c,x,1.15,z,1.15,'#f0b48c','#e33b2e'));return c}

function planform(pts,d){const s=new THREE.Shape(pts.map(p=>new THREE.Vector2(...p)));return new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.05,bevelThickness:.04,bevelSegments:2})}
export function jetWing(par,s,m,k=1){const g=G();par.add(g);M(planform([[0,.7*k],[s*2.6*k,-1.0*k],[s*2.6*k,-1.5*k],[0,-.9*k]],.09*k),m,g,[0,0,0],[Math.PI/2,0,0]);return g}
export function tornado(){const c=G(),b=G();c.add(b);c.body=b;b.position.y=1.5;const Gm=mat('#7d8f86',{roughness:.45,metalness:.2}),D=mat('#4f5f58',{roughness:.5});
  M(new THREE.LatheGeometry([[0,3.4],[.12,3.05],[.42,2.2],[.68,1.2],[.78,0],[.78,-1.6],[.62,-2.6],[0,-2.65]].reverse().map(p=>new THREE.Vector2(...p)),28),Gm,b,[0,.5,0],[Math.PI/2,0,0]);
  M(new THREE.LatheGeometry([[0,3.42],[.12,3.07],[.3,2.62],[0,2.6]].reverse().map(p=>new THREE.Vector2(...p)),24),'#20242a',b,[0,.5,.02],[Math.PI/2,0,0],[1.04,1,1.04],false);
  for(const s of[-1,1]){M(RB(.62,.85,2.8,.16),D,b,[s*.85,.42,-.7]);M(RB(.5,.68,.1,.04),'#111418',b,[s*.85,.42,.72]);
    M(CY(.34,.42,.6),mat('#30343a',{metalness:.7}),b,[s*.42,.45,-2.75],[Math.PI/2,0,0]);
    const f=M(new THREE.ConeGeometry(.3,1.7,16),new THREE.MeshBasicMaterial({color:'#ff9d2b',transparent:true,opacity:.95}),b,[s*.42,.45,-3.8],[-Math.PI/2,0,0],[1,1,1],false);f.castShadow=false;(c.fl??=[]).push(f)}
  c.wings=[-1,1].map(s=>{const w=jetWing(b,s,Gm);w.position.set(s*.9,.72,-.2);return w});
  for(const s of[-1,1])M(planform([[0,.4],[s*1.15,-.5],[s*1.15,-.85],[0,-.6]],.07),D,b,[s*.6,.5,-2.3],[Math.PI/2,0,0]);
  M(planform([[-.8,0],[.55,1.9],[1.15,1.9],[1,0]],.1),D,b,[.05,1.1,-1.6],[0,Math.PI/2,0]);
  M(SP(.5),mat('#ffb347',{roughness:.05,metalness:.3}),b,[0,1.05,.45],[0,0,0],[.85,.75,1.9]);
  c.eyes=eyes(b,{x:.36,y:1.22,z:1.35,r:.4,lid:'#5d6f66'});c.mouth=mouth(b,[0,.12,2.02],.72,.32,.32);
  c.arms=[-1,1].map(s=>arm(b,s,.75,.1,1.2,'#4f5f58',1.05));c.legs=[-1,1].map(s=>leg(c,s*.42,1.6,0,1.6,'#4f5f58','#ff7a1a'));return c}

export function dick(){const c=G(),b=G();c.add(b);c.body=b;b.position.y=2.1;
  const cv=document.createElement('canvas');cv.width=2048;cv.height=1024;const g=cv.getContext('2d');g.fillStyle='#fbf7ef';g.fillRect(0,0,2048,1024);
  // u around, v along
  for(const u of[.17,.23,.77,.83])for(let i=0;i<26;i++){g.fillStyle='#22405e';g.beginPath();g.roundRect(u*2048-14,1024-163-i*26,28,13,6);g.fill()}
  for(const u of[.27,.73]){g.fillStyle='#ff8a1e';g.fillRect(u*2048-18,0,36,1024);g.fillStyle='#7a2cd0';g.fillRect(u*2048+(u<.5?22:-40),0,18,1024)}
  const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;
  const pr=[[.01,3.9],[.5,3.75],[1.05,3.3],[1.5,2.5],[1.72,1.4],[1.78,0],[1.7,-1.6],[1.3,-3],[.7,-4.2],[.25,-5],[.01,-5.1]].reverse().map(p=>new THREE.Vector2(...p));
  const pts=new THREE.SplineCurve(pr).getPoints(40).map(p=>new THREE.Vector2(Math.max(p.x,.001),p.y));
  c.hull=M(new THREE.LatheGeometry(pts,48,Math.PI),new THREE.MeshStandardMaterial({map:tx,roughness:.3}),b,[0,1.5,0],[Math.PI/2,0,0],[1,1,1.12]);
  M(SP(1),mat('#f0e4cf'),b,[0,.45,1.1],[0,0,0],[1.4,1.05,1.9]);
  M(RB(1.9,.34,.4,.15),mat('#1a2634',{roughness:.05}),b,[0,2.95,2.35],[-.75,0,0]);
  c.wings=[-1,1].map(s=>{const w=G();w.position.set(s*1.4,1.05,.3);b.add(w);M(planform([[0,1.3],[s*4.6,-1.9],[s*4.6,-2.5],[0,-1.5]],.16),mat('#dcdfe6'),w,[0,0,0],[Math.PI/2,0,0]);
    for(const[x,z]of[[1.3,.75],[2.8,-.3]]){M(CY(.42,.34,1.1),'#7a2cd0',w,[s*x,-.55,z],[Math.PI/2,0,0]);M(CY(.36,.36,.06),'#15171c',w,[s*x,-.55,z+.55],[Math.PI/2,0,0]);M(new THREE.ConeGeometry(.13,.25,12),'#dcdfe6',w,[s*x,-.55,z+.65],[Math.PI/2,0,0])}return w});
  M(planform([[-1.3,0],[.4,2.9],[1.3,2.9],[1.1,0]],.18),'#ff8a1e',b,[.09,2.1,-3.5],[0,Math.PI/2,0]);
  for(const s of[-1,1])M(planform([[0,.6],[s*1.9,-.5],[s*1.9,-.9],[0,-.6]],.1),mat('#dcdfe6'),b,[s*.5,1.8,-4],[Math.PI/2,0,0]);
  c.eyes=eyes(b,{x:.62,y:2.25,z:3.05,r:.58,lid:'#e6d8c0'});c.mouth=mouth(b,[0,1.05,3.72],1.5,.5,.15);
  for(const s of[-1,1])M(SP(.32),mat('#ff9aa8'),b,[s*1.15,1.35,3.1],[0,s*.6,0],[1,.7,.4],false);
  c.arms=[-1,1].map(s=>arm(b,s,1.5,.9,2.2,'#f0e4cf',1.4));c.legs=[-1,1].map(s=>leg(c,s*.75,2.1,.6,2.1,'#f0e4cf','#22b8ff',1.7));return c}

export function mega(){const c=dick(),b=c.body;c.eyes.position.y+=.15;
  c.hull.material=mat('#d3141b',{roughness:.3,metalness:.2});
  c.mouth.position.set(0,.25,3.35);c.mouth.scale.set(1.35,1.5,1.2);c.mouth.rotation.x=.55;
  const n=G();n.position.set(0,1.35,3.7);b.add(n);M(CY(.7,.95,.7),'#25262c',n,[0,0,.1],[Math.PI/2,0,0]);M(CY(.5,.62,.6),'#4a4d57',n,[0,0,.7],[Math.PI/2,0,0]);c.bit=bit(n,3,.4);c.bit.position.z=.9;
  c.jw=[-1,1].map(s=>{const w=jetWing(b,s,mat('#7d8f86'),1.5);w.position.set(s*1,2.9,-1);w.rotation.z=s*.5;return w});
  c.wheels=[];for(const s of[-1,1])for(const z of[-1.7,2.1]){const w=G();w.position.set(s*1.75,.35,z);b.add(w);M(CY(.85,.85,.6),'#17181c',w,[0,0,0],[0,0,Math.PI/2]);M(CY(.5,.5,.66,6),mat('#d5dae2',{metalness:.8,roughness:.25}),w,[0,0,0],[0,0,Math.PI/2]);c.wheels.push(w)}
  for(const s of[-1,1])M(CY(.07,.07,3.6),mat('#dfe4ea',{metalness:.9,roughness:.2}),b,[s*.8,3.45,-.6],[Math.PI/2,0,0]);
  c.eyes.p.forEach(p=>{p.children[0].material=new THREE.MeshBasicMaterial({color:'#ffdf2b'})});return c}

export function mueller(){const c=G(),b=G();c.add(b);c.body=b;const sk='#f2b796',ro='#3f6fb0';
  M(new THREE.LatheGeometry([[.01,0],[.85,.02],[.8,.6],[.78,1.2],[.6,1.9],[.3,2.2],[.01,2.25]].map(p=>new THREE.Vector2(...p)),28),mat(ro,{roughness:.9}),b,[0,.55,0]);
  for(let i=-2;i<=2;i++)M(RB(.05,1.5,.05,.02),'#e8e2d0',b,[i*.28,1.25,.78-Math.abs(i)*.09],[-.03,0,0],[1,1,1],false);
  M(new THREE.TorusGeometry(.8,.09,10,30),'#e8c33a',b,[0,1.55,0],[Math.PI/2,0,0]);
  const h=G();h.position.y=3.15;b.add(h);c.head=h;M(SP(.72),sk,h,[0,0,0],[0,0,0],[1,1.08,.95]);
  for(const s of[-1,1]){M(SP(.17),sk,h,[s*.72,-.02,0]);M(SP(.22),mat('#d9d9de',{roughness:1}),h,[s*.6,.22,-.2],[0,0,0],[.8,1.1,1.4])}
  M(SP(.2),'#e88f78',h,[0,-.08,.74],[0,0,0],[1,.95,1]);
  c.stache=M(RB(.8,.2,.2,.09),mat('#d9d9de',{roughness:1}),h,[0,-.3,.68]);
  c.eyes=eyes(h,{x:.27,y:.2,z:.52,r:.23,lid:sk});c.eyes.b.forEach(e=>{e.children.length;e.material=mat('#d9d9de',{roughness:1});e.scale.set(1.1,1.4,1.2)});
  c.mouth=mouth(h,[0,-.5,.58],.44,.2);
  c.arms=[-1,1].map(s=>arm(b,s,.62,2.15,.05,ro,1.15));
  c.legs=[-1,1].map(s=>{const g=G();g.position.set(s*.32,.7,0);c.add(g);M(CY(.13,.13,.6),sk,g,[0,-.35,0]);M(RB(.42,.26,.85,.12),mat('#8a4b2a',{roughness:.95}),g,[0,-.57,.16]);return g});return c}
