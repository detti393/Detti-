LEN['480']=22;LEN['2']=4;LEN['2027?!']=10;
function clock(t){const T0=S.H+.75;const left=Math.max(0,120*(1-t/T0));const s=86400-left,h=Math.floor(s/3600)%24,m=Math.floor(s/60)%60,q=Math.floor(s)%60;return [String(h).padStart(2,'0')+':'+String(m).padStart(2,'0')+':'+String(q).padStart(2,'0'),left]}
function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,800,W/2,H/2,1350);v.addColorStop(0,'rgba(5,5,30,0)');v.addColorStop(1,'rgba(5,5,30,.4)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t<S.A2||(t>=S.F&&t<S.G))lines(.8,t);if(t>=S.H&&t<S.I)lines(1,t);
 if(t<S.H){const[c,l]=clock(t),d=l<30,p=1+(d?.06:.03)*Math.max(0,Math.sin(t*(d?14:7)));o.save();o.translate(W/2,205);o.scale(p,p);o.fillStyle='rgba(10,8,24,.85)';o.beginPath();o.roundRect(-270,-74,540,148,40);o.fill();o.strokeStyle=d?'#ff3b2a':'#ffd23a';o.lineWidth=8;o.stroke();o.restore();txt(c,W/2,212,112*p,d?'#ff5a4a':'#ffffff',{lw:.1})}
 if(t<S.B)txt('SCHAFFT ER ES BIS MITTERNACHT?',W/2,355,fit('SCHAFFT ER ES BIS MITTERNACHT?',92,880),'#ffd23a',{});
 if(t>=S.B&&t<S.C)chip('📍 ZUHAUSE: '+Math.round(mix(486,480,(t-S.B)/2.6))+' km',W/2,365,t-S.B,'#7ad8ff',72);
 if(t>=S.D&&t<S.E)flash(S.D+.27,.22,1);
 if(t>=S.H&&t<S.I){const u=t-S.H,L=S.I-S.H;let s_,c='#ffffff',z=300;if(u<.75){s_=clock(t)[0].slice(3)}else{const k=(u-.75)/(L-.75);s_=k<.42?'2027':'2028';c=k<.42?'#ffd23a':'#ff5a3d';z=390}const n=Math.floor(u*12);txt(s_,W/2+(u>.75?noi(t,2)*10:0),480,z,c,{sc:1+.08*Math.sin(t*30),lw:.12});if(u>.75+(L-.75)*.42)txt('UPS.',W/2,760,170,'#fff',{sc:back((u-.75-(L-.75)*.42)/.15),rot:-.06})}
 caps(t);const w=1-t/.1;if(w>0){o.fillStyle=`rgba(255,240,200,${w*.7})`;o.fillRect(0,0,W,H)}flash(S.F+.42,.12,.7);flash(S.H,.14,.8);flash(S.H+.75,.16,.9);flash(S.I,.2,.95)}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>t<S.A2||(t>=S.D&&t<S.E)||(t>=S.F&&t<S.I)?3:t>=S.J?1:2;
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.6/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
