function overlay(t){o.clearRect(0,0,W,H);const v=o.createRadialGradient(W/2,H/2,750,W/2,H/2,1300);v.addColorStop(0,'rgba(5,0,20,0)');v.addColorStop(1,'rgba(5,0,20,.5)');o.fillStyle=v;o.fillRect(0,0,W,H);
 if(t<S.B){txt('SILVESTER, 23:58 UHR',W/2,230,fit('SILVESTER, 23:58 UHR',130,880),'#ffd23a',{rot:-.03});chip('⚡ 400 VOLT',W/2,385,1,'#ff6a5e',72)}
 if(t>=S.C&&t<S.D){const u=t-S.C;chip('🧀 KÄSE: '+Math.round(100+ss(0,1.9,u)*2400)+' %',W/2,300,u,'#ffd23a',88)}
 if(t>=S.D&&t<S.E){const d=(S.E-S.D)/3,k=Math.min(2,Math.floor((t-S.D)/d)),u=t-S.D-k*d;txt(String(3-k),W/2,440,480,['#53d8ff','#ffd23a','#ff4a5e'][k],{sc:mix(2,1,back(u/.14)),lw:.12})}
 if(t>=S.E+.1&&t<S.F)txt('PROST NEUJAHR!',W/2,330,fit('PROST NEUJAHR!',170,900),'#ffd23a',{sc:mix(1.8,1,back((t-S.E-.1)/.16)),rot:-.04});
 if(t>=S.F&&t<S.G)chip('RUHESTÖRUNG: 194 dB',W/2,300,t-S.F,'#ff6a5e',76);
 if(t>=S.G&&t<S.H)chip('HÖHE: '+Math.round(800+(t-S.G)*9000).toLocaleString('de-DE')+' m',W/2,300,t-S.G,'#5fd0ff',84);
 if((t>=S.I&&t<S.J)||(t>=S.K&&t<S.L))chip('📡 HOUSTON',W/2,300,1,'#ffd23a',76);
 if(t>=S.L&&t<S.M)chip('MOND, 0:07 UHR',W/2,300,t-S.L,'#ffd23a',84);
 if(t>=S.O&&t<T.m2[0]-.04){const u=t-S.O;[0,1,2].forEach(i=>{const a=u-.05-i*.17;if(a>0)txt('KLOPF!',[230,830,300][i],[430,560,720][i],130,'#fff',{rot:[-.15,.12,-.1][i],sc:back(a/.1)})})}
 if(t>=S.Q&&t<T.m3[0]-.05)txt('*schnüffel*',W/2,1470,110,'#a6e36b',{sc:back((t-S.Q)/.15)});
 if(t>=S.R){const u=t-S.R;txt('2027',W/2,330,300,'#ffd23a',{sc:mix(2,1,back(u/.2)),lw:.13});if(u>1.66)txt('MARKIER DEN RACLETTE-CHEF 👇',W/2,1470,fit('MARKIER DEN RACLETTE-CHEF 👇',120,900),'#fff',{sc:back((u-1.66)/.18)})}
 caps(t);flash(S.E,.3,.95);flash(S.H,.18,.7);flash(S.L+.6,.12,.7);flash(S.R,.15,.8);
}
window.draw=t=>{window.t=t;scene3d(t);overlay(t)};window.S=S;window.TT=T;window.ready=1;
