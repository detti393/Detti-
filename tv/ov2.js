function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,800,W/2,H/2,1350);v.addColorStop(0,'rgba(10,10,30,0)');v.addColorStop(1,'rgba(10,10,30,.34)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t>=S.G&&t<S.I)lines(.45+.45*ss(0,1,t-S.G),t);
 if(t<S.B){txt('KOMMT ER',W/2,215,128,'#ffffff',{});txt('DURCH DEN TÜV?',W/2,380,fit('DURCH DEN TÜV?',150,900),'#ffd23a',{})}
 if(t>=S.C&&t<S.D)chip('MOTOR: FEHLT',W/2,290,t-S.C,'#ff5a4a',88);
 if(t>=T.t3[0]&&t<S.F)chip('KILOMETER: ALLE',W/2,290,t-T.t3[0],'#ffd23a',88);
 if(t>=S.F+.8&&t<S.G)chip('BREMSEN: KEINE ZEIT',W/2,290,t-S.F-.8,'#ff5a4a',84);
 if(t>=T.t5[0]&&t<S.O)chip('WISCHWASSER: LEER',W/2,290,t-T.t5[0],'#ff5a4a',84);
 caps(t);flash(S.D+.42,.12,.5);flash(S.H,.12,.7);flash(S.K,.12,.6);flash(S.L,.1,.4)}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>t>=S.G&&t<S.J||t>=S.K&&t<S.L?3:t>=S.D&&t<S.E?2:1;
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.6/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
