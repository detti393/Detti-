const wham=(s,x,y,sz,c,u,rot=0)=>{if(u>0&&u<.55)txt(s,x,y,sz,c,{rot,sc:mix(2.4,1,back(u/.11)),al:cl((.55-u)*7)})};
const emo=(e,x,y,s,r=0)=>{o.save();o.translate(x,y);o.rotate(r);o.font=`${s}px "Noto Color Emoji"`;o.textAlign='center';o.textBaseline='middle';o.fillStyle='#fff';o.fillText(e,0,0);o.restore()};
function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,780,W/2,H/2,1330);v.addColorStop(0,'rgba(20,0,20,0)');v.addColorStop(1,'rgba(20,0,20,.42)');o.fillStyle=v;o.fillRect(0,0,W,H);
 const chase=t<S.G||t>=S.I,fast=(t>=S.E2&&t<S.F)||(t>=S.A2&&t<S.B);if(fast)lines(1,t);else if(chase)lines(.4,t);
 const goal=S.G;if(t<goal){const left=Math.max(0,30*(1-t/goal)),dang=left<10,p=dang?1+.07*Math.max(0,Math.sin(t*14)):1+.03*Math.max(0,Math.sin(t*6.5));
  o.save();o.translate(W/2,185);const w=820;o.fillStyle='rgba(10,6,20,.82)';o.beginPath();o.roundRect(-w/2-20,-26,w+40,52,26);o.fill();const k=cl(t/goal);const gr=o.createLinearGradient(-w/2,0,w/2,0);gr.addColorStop(0,'#ff3b2a');gr.addColorStop(1,'#ffd23a');o.fillStyle=gr;o.beginPath();o.roundRect(-w/2,-12,Math.max(24,w*k),24,12);o.fill();const X_=-w/2+w*k;emo('🔌',w/2-6,-4,86);
  const near=t<S.C?.12:t<S.D?.10:t<S.E?.055:t<S.E2?.08:t<S.F?.2:t<S.F2?.12:mix(.1,.04,(t-S.F2)/(S.G-S.F2));emo('👹',X_-w*near-20,-4,84);emo('🏃',X_+10,-6,84+6*Math.sin(t*18));o.restore();
  txt(left.toFixed(1).replace('.',','),W/2,292,112*p,dang?'#ff3b2a':'#fff',{lw:.17,rot:dang?.03*Math.sin(t*30):0})}
 if(t<S.A2)txt('30 SEKUNDEN ZUM ÜBERLEBEN',W/2,400,fit('30 SEKUNDEN ZUM ÜBERLEBEN',84,800),'#ffd23a',{sc:back(t/.15+.5)});
 if(t>=S.B&&t<S.C)txt('⬇️',W/2,560+20*Math.sin(t*14),130,'#fff',{sc:back((t-S.B-.6)/.15)});
 wham('AUTSCH!',330,620,190,'#ff5a3d',t-S.C-.74,-.1);
 wham('SCHWUPP!',W/2,560,200,'#5fd0ff',t-S.D-.05,-.06);wham('RATSCH!',700,600,190,'#fff',t-S.D2-.05,.1);
 if(t>=S.E2&&t<S.F)wham('WUUUSCH!',W/2,1180,190,'#5fd0ff',t-S.E2-.6,-.06);
 wham('PLOPP!',W/2,620,290,'#5dffa0',t-goal-.03,-.05);
 wham('BUMM!',W/2,1250,280,'#ff5a3d',t-S.H-.32,.05);wham('ZACK!',W/2,560,260,'#ffd23a',t-S.H2-.34,-.05);
 caps(t);const w=1-t/.1;if(w>0){o.fillStyle=`rgba(255,240,200,${w*.8})`;o.fillRect(0,0,W,H)}for(const x of['A2','C','D','E','F'])flash(S[x],.08,.45);flash(goal,.14,.9);flash(S.H2+.34,.12,.8);flash(S.I,.1,.6)}
const gc=document.getElementById('g'),bc=document.createElement('canvas');bc.width=W;bc.height=H;gc.after(bc);const bx=bc.getContext('2d');
const nb=t=>2;
window.draw=t=>{const n=nb(t);for(let i=0;i<n;i++){window.t=t+i/n*.5/30;scene3d(window.t);bx.globalAlpha=1/(i+1);bx.drawImage(gc,0,0)}window.t=t;overlay(t)};window.S=S;window.TT=T;window.ready=1;
