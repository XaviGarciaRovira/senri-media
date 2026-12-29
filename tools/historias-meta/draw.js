window.__sdraw=async(d,base)=>{
const L=async(n,f,w)=>{const x=new FontFace(n,'url('+base+'fonts/'+f+')',{weight:w});await x.load();document.fonts.add(x)};
if(!window.__sf){for(const a of window.__FN)await L(...a);window.__sf=1}
const ic=new Image();ic.src=base+'icons/icon-192.png';await ic.decode();
const c=document.createElement('canvas');c.width=1080;c.height=1920;const x=c.getContext('2d');
const Z='SZ',K='SK, SK2, SK4';x.fillStyle='#EDF0EA';x.fillRect(0,0,1080,1920);
const T=(t,X,Y,H,font,col)=>{x.font=font;x.fillStyle=col;const m=x.measureText(t);x.fillText(t,X,Y+(H-m.fontBoundingBoxAscent-m.fontBoundingBoxDescent)/2+m.fontBoundingBoxAscent);return m.width};
const W=(t,f)=>{x.font=f;return x.measureText(t).width};const N=(f)=>{x.font=f;const m=x.measureText('A');return m.fontBoundingBoxAscent+m.fontBoundingBoxDescent};
x.save();x.globalAlpha=.07;const kf='600 820px '+K;T(d.kanji,1140-W(d.kanji,kf),1000,820,kf,'#36563C');x.restore();
x.save();x.globalAlpha=.55;x.strokeStyle='#CFD9CE';x.lineWidth=6;for(let r=0;r<7;r++)for(let q=0;q<9;q++){x.save();x.beginPath();x.rect(q*120,1500+r*60,120,60);x.clip();x.beginPath();x.arc(q*120+60,1560+r*60,41.5,Math.PI,2*Math.PI);x.stroke();x.restore()}x.restore();
const R=(a,b,w,h,r,f,s)=>{x.beginPath();x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath();if(f){x.fillStyle=f;x.fill()}if(s){x.strokeStyle=s;x.lineWidth=3;x.stroke()}};
let y=270;x.save();R(90,y,84,84,20);x.clip();x.imageSmoothingQuality='high';x.drawImage(ic,90,y,84,84);x.restore();T('Senri',196,y,84,'700 44px '+Z,'#36563C');y+=124;
let f='700 34px '+Z,h=N(f)+24;R(90,y,W(d.chip,f)+56,h,h/2,'#36563C');T(d.chip,118,y,h,f,'#fff');y+=h+40;
const P=(t,w,z,lh,col)=>{const f=w+' '+z+'px '+Z,fb='700 '+z+'px '+Z;for(const l of t.split('\n')){let b=false;const ws=[];for(const s of l.split('**')){for(const p of s.split(/(?<= )/))if(p)ws.push([p,b]);b=!b}let X=90;for(const [p,b] of ws){const F=b?fb:f;if(X>90&&X+W(p.trimEnd(),F)>990){X=90;y+=lh}X+=T(p,X,y,lh,F,b?'#C8432B':col)}y+=lh}y+=40};
P(d.title,700,88,98.56,'#1D2A22');
if(d.jp){f='600 96px '+K;h=window.__JH||N(f);h+=42;R(91.5,y+1.5,897,h-3,26.5,'#F8F9F5','#CFD9CE');T(d.jp,540-W(d.jp,f)/2,y,h,f,'#36563C');y+=h+40}
if(d.text)P(d.text,500,44,59.4,'#4A564D');
f='700 44px '+Z;y+=6;const g='Toca el enlace ↓';T(g,540-W(g,f)/2,y,N(f),f,'#9A6400');window.__cta=y+N(f)/2;
f='500 34px '+Z;h=N(f);T('senrijapanese.com',540-W('senrijapanese.com',f)/2,1920-330-h,h,f,'#5B675E');return c};
