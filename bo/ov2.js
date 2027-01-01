function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,800,W/2,H/2,1350);v.addColorStop(0,'rgba(5,5,30,0)');v.addColorStop(1,'rgba(5,5,30,.4)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t>=S.K&&t<S.L)lines(.7,t);
 if(t<S.L){const f=Math.max(0,1-t/(S.L-.02)),x0=110,x1=970,y=t<S.C?345:225,x=x0+(x1-x0)*f,hot=f<.25;
  if(t<S.C)txt('WANN GEHT ER HOCH?',W/2,215,fit('WANN GEHT ER HOCH?',140,920),'#ffd23a',{});
  o.lineCap='round';o.strokeStyle='rgba(10,8,24,.85)';o.lineWidth=46;o.beginPath();o.moveTo(x0,y);o.lineTo(x1,y);o.stroke();
  o.strokeStyle='#4a4252';o.lineWidth=18;o.beginPath();o.moveTo(x0,y);o.lineTo(x1,y);o.stroke();o.strokeStyle=hot?'#ff4a2a':'#e9d5a4';o.lineWidth=22;o.beginPath();o.moveTo(x0,y);for(let i=x0;i<=x;i+=12)o.lineTo(i,y+Math.sin(i*.06)*4);o.stroke();
  const r=46+14*Math.sin(t*46),g=o.createRadialGradient(x,y,4,x,y,r*1.7);g.addColorStop(0,'#ffffff');g.addColorStop(.25,'#ffe27a');g.addColorStop(.6,'rgba(255,120,30,.75)');g.addColorStop(1,'rgba(255,80,20,0)');o.fillStyle=g;o.beginPath();o.arc(x,y,r*1.7,0,7);o.fill();for(let i=0;i<9;i++){const q=(t*3+rnd(i))%1,a=rnd(i+3)*6.28;o.fillStyle=`rgba(255,220,120,${1-q})`;o.beginPath();o.arc(x+Math.cos(a)*q*90,y+Math.sin(a)*q*80,7*(1-q)+2,0,7);o.fill()}}
 if(t>=S.K&&t<S.L){const u=t-S.K,L=S.L-S.K,n=3-Math.min(2,Math.floor(u/L*3)),q=(u/L*3)%1;txt(String(n),W/2,560,420,n===1?'#ff4a2a':'#ffffff',{sc:1.25-.3*q,lw:.1})}
 if(t>=S.L+.35&&t<S.M)txt('PSSSCHT.',W/2,430,170,'#ffffff',{sc:back((t-S.L-.35)/.15),rot:-.04});
 caps(t);flash(S.L,.16,.85)}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>t<S.B||t>=S.K&&t<S.L?3:t>=S.E&&t<S.F||t>=S.L&&t<S.M?2:1;
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.6/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
