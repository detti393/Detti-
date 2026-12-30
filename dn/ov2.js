const wham=(s,x,y,sz,c,u,rot=0)=>{if(u>0&&u<.55)txt(s,x,y,sz,c,{rot,sc:mix(2.4,1,back(u/.11)),al:cl((.55-u)*7)})};
const emo=(e,x,y,s,r=0)=>{o.save();o.translate(x,y);o.rotate(r);o.font=`${s}px "Noto Color Emoji"`;o.textAlign='center';o.textBaseline='middle';o.fillStyle='#fff';o.fillText(e,0,0);o.restore()};
function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,780,W/2,H/2,1330);v.addColorStop(0,'rgba(20,0,20,0)');v.addColorStop(1,'rgba(20,0,20,.42)');o.fillStyle=v;o.fillRect(0,0,W,H);
 const chase=t<S.J,fast=(t>=S.H2&&t<S.I)||(t>=S.A2&&t<S.B);if(fast)lines(1,t);else if(chase&&t<S.E)lines(.45,t);
 const goal=S.I2+1.49;if(t<S.J){const left=Math.max(0,30*(1-t/goal)),dang=left<10,p=dang?1+.07*Math.max(0,Math.sin(t*14)):1+.03*Math.max(0,Math.sin(t*6.5));
  o.save();o.translate(W/2,185);const w=820;o.fillStyle='rgba(10,6,20,.82)';o.beginPath();o.roundRect(-w/2-20,-26,w+40,52,26);o.fill();const k=cl(t/goal);const gr=o.createLinearGradient(-w/2,0,w/2,0);gr.addColorStop(0,'#ff3b2a');gr.addColorStop(1,'#ffd23a');o.fillStyle=gr;o.beginPath();o.roundRect(-w/2,-12,Math.max(24,w*k),24,12);o.fill();const X_=-w/2+w*k;emo('🚪',w/2-6,-4,86);
  const near=t<S.A2?.10:t<S.C?.12:t<S.E?.10:t<S.F?.055:t<S.G?.12:t<S.H?.05:t<S.H2?.07:t<S.I?.2:.09;emo('🥙',X_-w*near-20,-4,92,t*9);emo('🏃',X_+10,-6,84+6*Math.sin(t*18));o.restore();
  txt(left.toFixed(1).replace('.',','),W/2,292,112*p,dang?'#ff3b2a':'#fff',{lw:.17,rot:dang?.03*Math.sin(t*30):0})}
 if(t<S.A2)txt('30 SEKUNDEN ZUM ÜBERLEBEN',W/2,400,fit('30 SEKUNDEN ZUM ÜBERLEBEN',84,800),'#ffd23a',{sc:back(t/.15+.5)});
 if(t>=S.B&&t<S.C){const u=t-S.B;txt('⬇️',W/2,620+20*Math.sin(t*14),150,'#fff',{sc:back((u-.45)/.15)})}
 [[1.08+0,'BUMM!',300,640],[S.F+.12-S.C+.0,'',0,0]].forEach(()=>{});
 wham('KNIRSCH!',W/2,640,190,'#ff5a3d',t-S.C-1.72,-.08);
 if(t>=S.F&&t<S.G){[[.12,300,700],[.5,780,760],[.85,320,860],[1.62,770,690],[1.95,320,740]].forEach(([a,x,y],i)=>wham(['PLATSCH!','BUMM!','PLATSCH!','BUMM!','PLATSCH!'][i],x,y,140,['#ff5a3d','#ffd23a'][i%2],t-S.F-a,i%2?.1:-.1))}
 if(t>=S.H2&&t<S.I)wham('WUUUSCH!',W/2,1330,200,'#5fd0ff',t-S.H2-.42,-.06);
 wham('KLONK!',W/2,640,280,'#fff',t-goal,.04);
 if(t>=S.J&&t<S.K)txt('GERETTET?',W/2,400,170,'#5dffa0',{sc:back((t-S.J-.62)/.16)});
 [.05,.32,.56].forEach((h,i)=>wham('BONK!',[330,760,W/2][i],[560,690,480][i],[190,220,290][i],'#ff5a3d',t-S.M-h,[-.12,.1,-.05][i]));
 caps(t);const w=1-t/.1;if(w>0){o.fillStyle=`rgba(255,240,200,${w*.8})`;o.fillRect(0,0,W,H)}for(const x of['A2','D','F','H2','I'])flash(S[x],.08,.5);flash(goal,.14,.9);flash(S.N,.16,.95)}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>t>=S.J&&t<S.M?1:2;
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.5/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
