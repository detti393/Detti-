function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,700,W/2,H/2,1300);v.addColorStop(0,'rgba(10,4,10,0)');v.addColorStop(1,'rgba(10,4,10,.55)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t<S.C){txt('AUSNAHMEZUSTAND',W/2,215,fit('AUSNAHMEZUSTAND',140,920),'#ffffff',{});txt('KOMMT DIE FEUERWEHR DURCH?',W/2,345,fit('KOMMT DIE FEUERWEHR DURCH?',110,900),'#ffd23a',{})}
 if(t>=S.C&&t<S.K){const T1=S.J+.9,l=Math.max(1,Math.ceil(15*(1-(t)/T1))),d=l<6,p=1+(d?.07:.03)*Math.max(0,Math.sin(t*(d?15:8)));o.save();o.translate(W/2,215);o.scale(p,p);o.fillStyle='rgba(12,6,14,.85)';o.beginPath();o.roundRect(-330,-78,660,156,40);o.fill();o.strokeStyle=d?'#ff3b2a':'#ffd23a';o.lineWidth=8;o.stroke();o.restore();txt(t<T1?'NOCH '+l+' SEK.':'GERETTET!',W/2,222,104*p,t<T1?(d?'#ff5a4a':'#ffffff'):'#7dff9a',{lw:.1})}
 if(t>=S.H&&t<S.I)lines(.5,t);
 caps(t);flash(S.H+.55,.14,.75);const e=(t-S.END+.28)/.25;if(e>0){o.fillStyle=`rgba(5,2,8,${Math.min(1,e)*.75})`;o.fillRect(0,0,W,H)}}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>t>=S.H&&t<S.I?3:t<S.B?2:1;
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.6/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
