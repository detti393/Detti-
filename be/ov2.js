function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,800,W/2,H/2,1350);v.addColorStop(0,'rgba(5,5,30,0)');v.addColorStop(1,'rgba(5,5,30,.4)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t<S.B)lines(.6,t);if(t>=S.H&&t<S.I)lines(.8,t);
 if(t<S.C){txt('SILVESTER IN BERLIN',W/2,215,fit('SILVESTER IN BERLIN',110,900),'#ffffff',{});txt('WARUM JAGEN SIE IHN?',W/2,350,fit('WARUM JAGEN SIE IHN?',130,920),'#ffd23a',{})}
 caps(t);flash(S.H,.12,.5);flash(S.J,.12,.6)}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>t<S.B||t>=S.H&&t<S.I?3:t>=S.E&&t<S.F||t>=S.I&&t<S.K?2:1;
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.6/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
