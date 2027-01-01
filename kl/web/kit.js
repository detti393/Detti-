import * as THREE from 'three';
import {RoundedBoxGeometry} from 'x/geometries/RoundedBoxGeometry.js';
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const mc={},gc={};
export const mat=(c,o={})=>mc[c+JSON.stringify(o)]??=new THREE.MeshStandardMaterial({color:c,roughness:.42,metalness:0,...o});
export function M(geo,m,par,p=[0,0,0],r=[0,0,0],s=[1,1,1],sh=true){const g=new THREE.Mesh(geo,typeof m==='string'?mat(m):m);g.position.set(...p);g.rotation.set(...r);g.scale.set(...s);g.castShadow=sh;g.receiveShadow=true;par.add(g);return g}
export const RB=(w,h,d,r=.06)=>gc[[w,h,d,r]]??=new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01));
export const CY=(a,b,h,n=24)=>new THREE.CylinderGeometry(a,b,h,n);
export const SP=(r=1)=>new THREE.SphereGeometry(r,24,16);
export const G=(par,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);par&&par.add(g);return g};
export function tex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
export const ext=(pts,d,b=.05)=>new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(p=>new THREE.Vector2(...p))),{depth:d,bevelEnabled:b>0,bevelSize:b,bevelThickness:b,bevelSegments:3});

// ---------- Figuren
const fc={};
function faceTex(k,o){return fc[k]??=tex(256,256,(g)=>{const{m,b,lx,bl,moust,glasses,lash}=o;g.clearRect(0,0,256,256);g.lineCap='round';g.lineJoin='round';
 if(!glasses)for(const s of[-1,1]){const x=128+s*48;if(bl){g.strokeStyle='#1c1410';g.lineWidth=9;g.beginPath();g.moveTo(x-20,102);g.lineTo(x+20,102);g.stroke();continue}
  g.fillStyle='#fff';g.beginPath();g.ellipse(x,100,25,31,0,0,7);g.fill();g.fillStyle='#1c1410';g.beginPath();g.ellipse(x+lx*11,103,14,18,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+lx*11+5,96,5,0,7);g.fill();
  if(lash){g.strokeStyle='#1c1410';g.lineWidth=7;g.beginPath();g.arc(x,100,27,Math.PI*1.15,Math.PI*1.85);g.stroke();g.beginPath();g.moveTo(x+s*24,86);g.lineTo(x+s*36,76);g.stroke()}}
 if(glasses){g.fillStyle='#0b0d14';for(const s of[-1,1]){g.beginPath();g.roundRect(128+s*48-38,72,76,54,16);g.fill()}g.fillRect(110,84,36,12);g.fillStyle='#ffffff55';for(const s of[-1,1]){g.beginPath();g.moveTo(128+s*48-24,80);g.lineTo(128+s*48-8,80);g.lineTo(128+s*48-26,112);g.closePath();g.fill()}}
 g.strokeStyle=moust?'#8f8f9c':'#3a2418';g.lineWidth=moust?15:10;for(const s of[-1,1]){const x=128+s*48;g.beginPath();g.moveTo(x-s*24,60+b*16-(b<0?-4:0));g.lineTo(x+s*24,60-b*16);g.stroke()}
 const h=[0,16,34,54][m],w=[30,34,38,40][m],y=182;if(m===0){g.strokeStyle='#5a1c1c';g.lineWidth=9;g.beginPath();if(b>.2){g.moveTo(98,y+4);g.lineTo(158,y+4)}else{g.arc(128,y-22,34,.6,Math.PI-.6)}g.stroke()}
 else{g.fillStyle='#4a0f17';g.beginPath();g.roundRect(128-w,y-h/2,w*2,h,Math.min(h/2,20));g.fill();g.save();g.clip();g.fillStyle='#fff';g.fillRect(128-w,y-h/2,w*2,Math.min(12,h*.35));g.fillStyle='#e8697a';g.beginPath();g.ellipse(128,y+h/2,w*.6,h*.35,0,0,7);g.fill();g.restore()}
 if(moust){g.fillStyle='#e4e4ea';g.beginPath();g.roundRect(78,142,100,24,12);g.fill()}
})}
export function avatar({skin='#f0bd94',shirt='#e33',pants='#2b3550',hair='none',hc='#5a3420',moust=0,glasses=0,lash=0,tie,badge}){
 const c=G(),t=G(c,0,0,0);c.t=t;const id=skin+shirt+hair+moust+glasses+lash;
 M(RB(1,1.05,.52,.07),shirt,t,[0,.52,0]);
 if(tie)M(RB(.13,.7,.05,.02),tie,t,[0,.6,.27]);if(badge)M(RB(.24,.14,.04,.01),badge,t,[.27,.78,.27]);
 const h=G(t,0,1.07,0);c.h=h;M(CY(.2,.2,.12),skin,h,[0,.02,0]);M(RB(.78,.76,.74,.2),skin,h,[0,.44,0]);
 const fm=new THREE.MeshStandardMaterial({transparent:true,roughness:1,envMapIntensity:.6});M(new THREE.PlaneGeometry(.76,.76),fm,h,[0,.44,.376],[0,0,0],[1,1,1],false);
 let last;c.face=(m=0,b=0,lx=0,bl=0)=>{const k=[id,m,b,Math.round(lx*2),bl].join();if(k===last)return;last=k;fm.map=faceTex(k,{m,b,lx,bl,moust,glasses,lash});fm.needsUpdate=true};c.face();
 const H=(...a)=>M(RB(...a[0]),hc,h,a[1],a[2]||[0,0,0]);
 if(hair==='pony'){H([.86,.26,.84,.1],[0,.8,-.03]);H([.86,.62,.24,.1],[0,.5,-.33]);H([.84,.16,.12,.05],[.0,.76,.36],[.2,0,.05]);c.pony=G(h,0,.72,-.45);M(RB(.26,.26,.2,.06),'#ff4f8b',c.pony,[0,0,0]);M(RB(.3,.75,.26,.1),hc,c.pony,[0,-.35,-.14],[.25,0,0])}
 if(hair==='slick'){H([.85,.24,.84,.1],[0,.82,-.02],[-.08,0,0]);H([.85,.4,.22,.08],[0,.62,-.34]);H([.6,.2,.2,.08],[.06,.88,.3],[-.5,0,.1])}
 if(hair==='rest'){for(const s of[-1,1])H([.14,.3,.5,.06],[s*.39,.46,-.1]);H([.8,.3,.14,.06],[0,.44,-.35])}
 if(hair==='long'){H([.88,.24,.86,.1],[0,.82,-.02]);H([.9,.95,.26,.1],[0,.4,-.33]);for(const s of[-1,1])H([.15,.85,.4,.07],[s*.41,.38,-.02])}
 if(hair==='cap'||hair==='capF'){if(hair==='capF')0;M(RB(.88,.2,.86,.06),'#16223f',h,[0,.8,0]);M(CY(.58,.46,.2,20),'#ffffff',h,[0,.96,0]);M(RB(.8,.05,.32,.02),'#0c1224',h,[0,.73,.5],[.18,0,0]);M(RB(.18,.12,.05,.02),'#f2c230',h,[0,.82,.45])}
 if(hair==='helm'){M(RB(.96,.62,.94,.24),'#5b6b4f',h,[0,.72,-.05]);M(RB(.86,.2,.12,.05),'#f39a1f',h,[0,.72,.42]);M(RB(.5,.26,.2,.08),'#23262b',h,[0,.16,.42])}
 if(glasses===2){for(const s of[-1,1])M(RB(.1,.26,.26,.05),'#15171c',h,[s*.42,.44,0]);M(new THREE.TorusGeometry(.44,.035,8,20,Math.PI),'#15171c',h,[0,.5,0]);M(CY(.02,.02,.4,8),'#15171c',h,[.36,.26,.24],[1.1,0,.5])}
 c.a=[-1,1].map(s=>{const a=G(t,s*.68,.93,0);M(RB(.34,.74,.4,.07),shirt,a,[0,-.26,0]);M(RB(.33,.3,.39,.07),skin,a,[0,-.78,0]);return a});
 c.l=[-1,1].map(s=>{const a=G(c,s*.26,.02,0);M(RB(.47,.78,.5,.05),pants,a,[0,-.38,0]);M(RB(.49,.24,.6,.05),'#22242c',a,[0,-.86,.05]);return a});
 c.sit=()=>{c.l.forEach(l=>l.rotation.x=-1.5);c.a.forEach((a,i)=>a.rotation.set(-1.25,0,(i?-1:1)*.18))};return c}

// ---------- Fahrzeuge
const glow=tex(256,256,(g)=>{const r=g.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.12,'rgba(255,250,225,.95)');r.addColorStop(.35,'rgba(255,235,170,.32)');r.addColorStop(1,'rgba(255,220,140,0)');g.fillStyle=r;g.fillRect(0,0,256,256)});
export function flare(par,x,y,z,s=2){const m=new THREE.SpriteMaterial({map:glow,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true,toneMapped:false});const p=new THREE.Sprite(m);p.position.set(x,y,z);p.scale.setScalar(s);par.add(p);p.set=(k,sc=s)=>{p.visible=k>.02;m.opacity=k;p.scale.setScalar(sc)};p.set(0);return p}
const fireT=tex(128,128,(g)=>{const r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,230,1)');r.addColorStop(.3,'rgba(255,190,50,1)');r.addColorStop(.65,'rgba(255,80,10,.75)');r.addColorStop(1,'rgba(180,20,0,0)');g.fillStyle=r;g.fillRect(0,0,128,128)});
export const fireM=()=>new THREE.SpriteMaterial({map:fireT,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false});
const glassM=new THREE.MeshPhysicalMaterial({color:'#bfe4f5',transparent:true,opacity:.16,roughness:.03,metalness:0,depthWrite:false});
const chrome=mat('#d5dbe3',{metalness:.85,roughness:.22}),black=mat('#16181d',{roughness:.6});
export function wheel(par,x,y,z,r=.42,w=.34){const g=G(par,x,y,z);M(CY(r,r,w,22),black,g,[0,0,0],[0,0,Math.PI/2]);M(CY(r*.64,r*.64,w+.03,22),chrome,g,[0,0,0],[0,0,Math.PI/2]);for(let i=0;i<5;i++)M(RB(w+.05,r*.42,r*.2,.02),'#2a2d35',g,[0,Math.cos(i*1.2566+.6)*r*.38,Math.sin(i*1.2566+.6)*r*.38],[i*1.2566+.6,0,0],[1,1,1],false);return g}
export function car({color,kombi=1,sign,plate='B OHR 380',cases}){
 const c=G(),b=G(c);c.b=b;const P=new THREE.MeshPhysicalMaterial({color,roughness:.42,metalness:.1,clearcoat:1,clearcoatRoughness:.06}),L=kombi?2.35:1.95;
 // Seitenprofil unten
 M(ext([[-L,.38],[-L,.98],[-L+.12,1.08],[.75,1.08],[L-.18,.9],[L,.7],[L,.38]],1.8,.07),P,b,[-.9,0,0],[0,-Math.PI/2,0],[1,1,1]).rotation.set(0,-Math.PI/2,0);
 const body=b.children[b.children.length-1];body.position.set(.9,0,0);
 M(RB(1.98,.2,L*2+.12,.06),'#1d2026',b,[0,.36,0]);const um=mat('#7b828f',{roughness:.6,emissive:'#3a3f49',emissiveIntensity:.7});M(RB(1.5,.08,L*1.9,.03),um,b,[0,.25,0],[0,0,0],[1,1,1],false);M(CY(.07,.07,L*1.8),chrome,b,[.35,.2,-.2],[Math.PI/2,0,0]);M(RB(.7,.14,.9,.05),chrome,b,[.2,.2,-L*.55]);for(const z of[L*.62,-L*.62])M(CY(.06,.06,1.7),chrome,b,[0,.3,z],[0,0,Math.PI/2]);
 for(const s of[-1,1])for(const z of[-L*.62,L*.62])M(CY(.52,.52,.06,22),black,b,[s*.95,.44,z],[0,0,Math.PI/2],[1,1,1],false);
 // Dach und Säulen
 const zf=.72,zr=kombi?-L+.18:-L+.35,rt=2.04,rf=.12,rr=kombi?-L+.42:-L+.75;
 M(RB(1.62,.09,rf-rr+.2,.04),P,b,[0,rt,(rf+rr)/2]);
 const pil=(z0,z1,w=.07)=>{const l=Math.hypot(rt-1.06,z1-z0),a=Math.atan2(z1-z0,rt-1.06);for(const s of[-1,1])M(RB(w,l,.1,.02),P,b,[s*.83,(rt+1.06)/2,(z0+z1)/2],[a,0,s*.06])};pil(zf,rf+.05);pil(-.55,-.55);if(kombi)pil(-1.45,-1.45);pil(zr,rr-.05);
 const ws=Math.hypot(rt-1.06,zf-rf);M(new THREE.PlaneGeometry(1.6,ws),glassM,b,[0,1.55,(zf+rf)/2+.03],[-Math.atan2(zf-rf,rt-1.06),0,0],[1,1,1],false);
 for(const s of[-1,1]){M(new THREE.PlaneGeometry(rf-rr,.86),glassM,b,[s*.85,1.55,(rf+rr)/2],[0,s*Math.PI/2,0],[1,1,1],false);M(RB(.24,.17,.13,.05),P,b,[s*1.08,1.15,.55]);M(RB(.03,.05,L*1.6,.01),chrome,b,[s*.985,.72,0],[0,0,0],[1,1,1],false);if(kombi)M(RB(.05,.05,rf-rr,.02),chrome,b,[s*.68,rt+.1,(rf+rr)/2])}
 // Front
 M(RB(1.15,.2,.08,.03),'#101216',b,[0,.74,L+.05]);for(let i=0;i<2;i++)M(RB(1.1,.03,.1,.01),chrome,b,[0,.7+i*.08,L+.06],[0,0,0],[1,1,1],false);M(RB(1.3,.13,.08,.03),'#101216',b,[0,.45,L+.06]);
 const pt=tex(256,56,g=>{g.fillStyle='#fff';g.fillRect(0,0,256,56);g.fillStyle='#1c48b8';g.fillRect(0,0,24,56);g.fillStyle='#111';g.font='bold 42px "DejaVu Sans"';g.textAlign='center';g.fillText(plate,140,44,210)});const pm=new THREE.MeshStandardMaterial({map:pt,roughness:.4});
 M(new THREE.PlaneGeometry(.62,.14),pm,b,[0,.56,L+.12],[0,0,0],[1,1,1],false);M(new THREE.PlaneGeometry(.62,.14),pm,b,[0,.72,-L-.085],[0,Math.PI,0],[1,1,1],false);
 c.lm=new THREE.MeshStandardMaterial({color:'#f4f8ff',emissive:'#fff3c8',emissiveIntensity:.2,roughness:.1});const rl=new THREE.MeshStandardMaterial({color:'#c01018',emissive:'#ff1420',emissiveIntensity:.8});
 c.f=[-1,1].map(s=>{M(RB(.42,.18,.12,.05),c.lm,b,[s*.74,.78,L+.02],[0,s*.18,0]);M(RB(.4,.2,.08,.03),rl,b,[s*.74,.88,-L-.05]);return flare(b,s*.74,.79,L+.22,2.4)});
 c.light=k=>{c.lm.emissiveIntensity=.2+k*5;c.f.forEach(f=>f.set(k))};
 c.w=[];for(const z of[L*.62,-L*.62])for(const s of[-1,1])c.w.push(wheel(b,s*.9,.44,z));
 c.st=G(b,.42,1.1,.5);c.st.rotation.x=-.5;M(new THREE.TorusGeometry(.2,.035,8,22),black,c.st);
 for(const s of[-1,1]){M(RB(.62,.7,.16,.07),'#2b2e36',b,[s*.42,1.12,-.42]);M(RB(.32,.2,.13,.05),'#2b2e36',b,[s*.42,1.52,-.44])}
 if(sign){const st=tex(512,150,g=>{g.fillStyle='#fff';g.fillRect(0,0,512,150);g.fillStyle='#111';g.font='90px Anton';g.textAlign='center';g.fillText('FAHRSCHULE',256,112)});M(RB(1.3,.36,.24,.05),'#ffffff',b,[0,2.28,-.25]);for(const s of[1,-1])M(new THREE.PlaneGeometry(1.22,.32),new THREE.MeshStandardMaterial({map:st}),b,[0,2.28,-.25+s*.126],[0,s<0?Math.PI:0,0],[1,1,1],false)}
 if(cases)[[-.4,1.2,-1.75,.7,.36],[.38,1.18,-1.8,.62,.3],[-.1,1.5,-1.8,.6,.24],[.3,1.22,-1.2,.6,.3]].forEach(([x,y,z,w,h])=>{M(RB(w,h,.4,.04),'#e2151b',b,[x,y,z]);M(RB(w*.4,.06,.08,.02),black,b,[x,y+h/2,z+.12]);M(RB(w*.9,.05,.42,.01),black,b,[x,y,z])});
 c.ex=[-1,1].map(s=>{const p=new THREE.Sprite(fireM());p.position.set(s*.55,.42,-L-.3);b.add(p);p.visible=false;return p});
 c.fire=(k,t)=>c.ex.forEach((p,i)=>{p.visible=k>0;p.scale.set(.5+k*.7+.2*Math.sin(t*70+i),.5+k*.6,1);p.position.z=-L-.25-k*.35});
 c.seat=(av,s)=>{av.sit();av.scale.setScalar(.52);av.position.set(s*.42,.8,-.16);b.add(av);return av};return c}

const wingS=(pts,d,m,par,p)=>M(ext(pts,d,.04),m,par,p,[Math.PI/2,0,0]);
export function jet(){const c=G(),b=G(c,0,1.5,0);c.b=b;const g=mat('#84968c',{roughness:.5}),d=mat('#55655d',{roughness:.5});
 M(new THREE.LatheGeometry([[0,-2.65],[.62,-2.6],[.78,-1.6],[.78,0],[.68,1.2],[.42,2.6],[.12,3.6],[0,3.9]].map(p=>new THREE.Vector2(...p)),20),g,b,[0,.4,0],[Math.PI/2,0,0]);M(new THREE.ConeGeometry(.3,1,20),'#22262b',b,[0,.4,3.5],[Math.PI/2,0,0]);
 for(const s of[-1,1]){M(RB(.6,.8,2.9,.08),d,b,[s*.85,.32,-.7]);M(RB(.48,.62,.1,.03),'#0f1215',b,[s*.85,.32,.74]);M(CY(.34,.42,.6),mat('#2d3136',{metalness:.7}),b,[s*.42,.35,-2.75],[Math.PI/2,0,0]);
  wingS([[0,.4],[s*1.2,-.5],[s*1.2,-.9],[0,-.6]],.07,d,b,[s*.6,.4,-2.3])}
 c.fl=[-1,1].map(s=>[0,1,2,3].map(i=>{const p=new THREE.Sprite(fireM());p.position.set(s*.42,.35,-3.1-i*.45);p.scale.setScalar(.95-i*.17);b.add(p);return p})).flat();
 c.wg=[-1,1].map(s=>{const w=G(b,s*.9,.65,-.1);wingS([[0,.7],[s*3,-1],[s*3,-1.5],[0,-.9]],.09,g,w,[0,0,0]);return w});
 M(ext([[-.8,0],[.55,1.9],[1.15,1.9],[1,0]],.1,.04),d,b,[.05,1,-1.6],[0,Math.PI/2,0]);
 M(RB(.7,.35,1.7,.1),'#23272d',b,[0,.95,.75]);const gl=M(SP(1),glassM,b,[0,1.05,.8],[0,0,0],[.5,.85,1.15],false);c.gl=gl;
 c.gear=G(b);M(CY(.06,.06,.9),chrome,c.gear,[0,-.55,1.9]);wheel(c.gear,0,-1.1,1.9,.3,.2);for(const s of[-1,1]){M(CY(.06,.06,.8),chrome,c.gear,[s*.8,-.5,-.8]);wheel(c.gear,s*.8,-1.08,-.8,.34,.24)}return c}

export function a380(){const c=G(),b=G(c,0,3.2,0);c.b=b;const W=mat('#e4e7ec',{roughness:.35}),ac='#1fa6a0',or='#ffb11f';
 const tx=tex(2048,1024,(g)=>{g.fillStyle='#fdfdfb';g.fillRect(0,0,2048,1024);for(const u of[.195,.245,.755,.805])for(let i=0;i<34;i++){g.fillStyle='#24405c';g.beginPath();g.roundRect(u*2048-11,170+i*19,22,11,4);g.fill()}for(const u of[.285,.715]){g.fillStyle=ac;g.fillRect(u*2048-16,0,32,1024);g.fillStyle=or;g.fillRect(u*2048+(u<.5?20:-32),0,12,1024)}});
 const pr=[[.01,-9.4],[.35,-9.2],[.95,-7.6],[1.75,-5],[2.1,-2.5],[2.15,3],[2.05,5],[1.75,6.6],[1.2,7.8],[.55,8.5],[.01,8.7]].map(p=>new THREE.Vector2(...p));const pts=new THREE.SplineCurve(pr).getPoints(60).map(p=>new THREE.Vector2(Math.max(.001,p.x),p.y));
 M(new THREE.LatheGeometry(pts,40,Math.PI),new THREE.MeshStandardMaterial({map:tx,roughness:.3}),b,[0,0,0],[Math.PI/2,0,0],[1,1,1.12]);
 for(const[x,r]of[[-.95,.62],[-.33,.2],[.33,-.2],[.95,-.62]])M(RB(.56,.4,.12,.05),mat('#101b2a',{roughness:.05,metalness:.4}),b,[x,1.24,8.12-Math.abs(x)**2*.72],[-.72,r*-1.5,0]);
 for(const s of[-1,1]){const w=G(b,s*1.6,-.9,.6);wingS([[0,2.4],[s*8.5,-3.2],[s*8.5,-4.2],[0,-2.6]],.26,W,w,[0,0,0]);M(RB(.08,.9,.9,.03),or,w,[s*8.5,.2,-3.7]);
  for(const[x,z]of[[2.6,1.4],[5.3,-.5]]){M(CY(.78,.6,2.1),ac,w,[s*x,-.95,z],[Math.PI/2,0,0]);M(CY(.68,.68,.05),'#14171c',w,[s*x,-.95,z+1.05],[Math.PI/2,0,0]);M(new THREE.TorusGeometry(.73,.08,8,24),chrome,w,[s*x,-.95,z+1.05]);const f=G(w,s*x,-.95,z+1.09);for(let i=0;i<8;i++)M(RB(.12,.6,.03,.01),'#6b727d',f,[Math.sin(i*.785)*.33,Math.cos(i*.785)*.33,0],[0,0,-i*.785],[1,1,1],false);(c.fan??=[]).push(f);M(new THREE.ConeGeometry(.17,.3,14),'#fff',w,[s*x,-.95,z+1.2],[Math.PI/2,0,0])}
  wingS([[0,.9],[s*3.3,-1],[s*3.3,-1.6],[0,-1.1]],.16,W,b,[s*.6,.5,-7.4])}
 M(ext([[-2,0],[.9,4.6],[2.3,4.6],[1.9,0]],.24,.05),ac,b,[.12,1.4,-6.8],[0,Math.PI/2,0]);M(RB(.32,.7,1.6,.05),or,b,[0,4.6,-8.4]);
 c.gear=G(b);for(const[x,z]of[[0,5.6],[-1,-.3],[1,-.3],[-1,-1.9],[1,-1.9]]){M(CY(.12,.12,1.4),chrome,c.gear,[x,-2.2,z]);for(const s of[-1,1])wheel(c.gear,x+s*.3,-2.72,z,.46,.3)}
 c.ld=[-1,1].map(s=>flare(b,s*1.5,-.8,3.4,3.4));return c}

export function truck(){const c=G();const bl='#2563c9';M(RB(2.4,2.3,2.4,.18),bl,c,[0,2,8.2]);M(RB(2.1,.85,.1,.05),mat('#15202e',{roughness:.05}),c,[0,2.6,9.42]);M(RB(2.42,.5,2.6,.08),'#1a1d23',c,[0,.75,8.2]);
 for(const s of[-1,1])for(const z of[8.9,6.2,-1,-2.3,3])wheel(c,s*1.05,.5,z,.5,.4);
 const L=14.5,a=.265;const r=G(c,0,2.05,-.2);r.rotation.x=-a;const rt=tex(256,1024,g=>{g.fillStyle='#8d95a3';g.fillRect(0,0,256,1024);g.fillStyle='#6b7280';for(let i=0;i<64;i++)g.fillRect(0,i*16,256,5);for(const x of[0,222])for(let i=0;i<32;i++){g.fillStyle=i%2?'#ffd21f':'#17181c';g.fillRect(x,i*32,34,32)}});
 M(RB(2.6,.16,L,.03),'#5b6270',r);const pl=M(new THREE.PlaneGeometry(2.5,L-.1),new THREE.MeshStandardMaterial({map:rt,roughness:.5,metalness:.3}),r,[0,.09,0],[-Math.PI/2,0,0],[1,1,1],false);
 for(const s of[-1,1]){M(RB(.12,.3,L,.03),'#e23b2e',r,[s*1.32,.1,0]);for(let i=0;i<5;i++){const z=-3+i*2.2,h=2.05+(z+.2)*Math.tan(a);M(RB(.14,h-.4,.14,.02),'#e23b2e',c,[s*1.25,h/2+.1,z])}}
 M(RB(2.3,.2,10.5,.04),'#2a2e36',c,[0,.72,1.4]);
 const st=tex(512,96,g=>{g.fillStyle='#fff';g.fillRect(0,0,512,96);g.fillStyle='#d11';g.font='66px Anton';g.textAlign='center';g.fillText('KEINE RAMPE',256,72)});for(const x of[-1])M(new THREE.PlaneGeometry(2,.38),new THREE.MeshStandardMaterial({map:st}),c,[0,2.75,-4.2+.0],[0,Math.PI,0],[1,1,1],false).visible=false;
 c.st=st;return c}

export function shades(par){const g=G(par,0,.5,.42),m=new THREE.MeshPhysicalMaterial({color:'#07080c',roughness:.08,clearcoat:1,clearcoatRoughness:.03});g.m=m;for(const s of[-1,1]){M(RB(.31,.22,.07,.06),m,g,[s*.175,0,0]);M(RB(.03,.05,.42,.01),'#15171c',g,[s*.4,.03,-.2])}M(RB(.12,.05,.05,.02),'#15171c',g,[0,.05,0]);return g}
export function headset(h){const d='#15171c';for(const s of[-1,1])M(RB(.1,.26,.26,.05),d,h,[s*.42,.4,-.02]);M(new THREE.TorusGeometry(.44,.035,8,20,Math.PI),d,h,[0,.48,0]);M(CY(.02,.02,.4,8),d,h,[.38,.24,.24],[1.1,0,.5]);M(SP(.045),'#3fa9ff',h,[.475,.4,.02])}
