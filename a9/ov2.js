LEN['15']=8;
function uhr(t){const T0=S.N+.4,k=cl(t/T0),q=54000-Math.max(0,180*(1-k)),h=Math.floor(q/3600),m=Math.floor(q/60)%60,x=Math.floor(q)%60;return[String(h)+':'+String(m).padStart(2,'0')+':'+String(x).padStart(2,'0'),180*(1-k)]}

function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,800,W/2,H/2,1350);v.addColorStop(0,'rgba(10,10,30,0)');v.addColorStop(1,'rgba(10,10,30,.34)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t<S.B&&t<.62)lines(.55*(1-t/.62),t);if(t>=S.G+.42+.77&&t<S.G2)lines(.9,t);if(t>=S.M&&t<S.N)lines(1,t);
 if(t>=S.C1&&t<S.C2)chip('RUNDE 2',W/2,365,t-S.C1,'#ff5a4a',92);
 if(t>=S.D&&t<S.E)chip('📞 CHEF',W/2,365,t-S.D,'#5dffa0',88);
 if(t>=S.H&&t<S.I)chip('HÖHE 11.000 m',W/2,300,t-S.H,'#7ad8ff',88);if((t>=S.J&&t<S.K)||(t>=S.L&&t<S.M))chip('📡 TOWER',W/2,300,1,'#ffd23a',80);
 if(t>=S.M&&t<S.N)chip('LINKE SPUR FREI',W/2,300,t-S.M,'#ff5a4a',92);

 if(t<S.O){const[c,l]=uhr(t),d=l<45,p=1+(d?.06:.03)*Math.max(0,Math.sin(t*(d?14:7)));o.save();o.translate(W/2,205);o.scale(p,p);o.fillStyle='rgba(10,8,24,.85)';o.beginPath();o.roundRect(-270,-74,540,148,40);o.fill();o.strokeStyle=d?'#ff3b2a':'#ffd23a';o.lineWidth=8;o.stroke();o.restore();txt(c,W/2,212,112*p,d?'#ff5a4a':'#ffffff',{lw:.1})}
 if(t<S.C1){txt('SCHAFFT ER DEN',W/2,350,96,'#ffffff',{});txt('TERMIN UM 15 UHR?',W/2,462,fit('TERMIN UM 15 UHR?',130,880),'#ffd23a',{})}
 caps(t);const w=(1-t/.07)*.6;if(w>0){o.fillStyle=`rgba(255,255,255,${w})`;o.fillRect(0,0,W,H)}
 flash(S.G+.42,.14,.8);flash(S.H,.12,.6);flash(S.N,.1,.6);const e=S.END-t;if(e<.13){o.fillStyle=`rgba(255,${120+135*(1-e/.13)},${90+165*(1-e/.13)},${1-e/.13})`;o.fillRect(0,0,W,H)}}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>{for(const[a,b,n]of[['A','B',4],['B','D2',2],['D2','E',2],['E','F',3],['F','G',2],['G','G2',4],['H','I',3],['M','O',4],['R','U',3],['V','END',2]])if(t>=S[a]&&t<S[b])return n;return 1};
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.62/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
