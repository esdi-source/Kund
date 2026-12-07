// Eingebautes Beispielspiel: zeigt sofort, was die Schmiede baut – auch ohne API-Key.
export const DEMO_HTML = `<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<title>Funkenflug</title>
<meta name="theme-color" content="#ff7a1a">
<meta name="description" content="Ein Funke aus der Esse weicht fallenden Ambossen aus und sammelt Glut.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>html,body{margin:0;height:100%;overflow:hidden;background:#140c1c;touch-action:none;user-select:none;-webkit-user-select:none}canvas{display:block;width:100%;height:100%}</style>
</head><body><canvas id="c"></canvas><script>
const cv=document.getElementById('c'),cx=cv.getContext('2d');
let W=0,H=0,S=1;
function fit(){const d=Math.min(2,window.devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);S=Math.min(W,H)/400}
addEventListener('resize',fit);fit();
let state='start',score=0,t=0,spawn=0,shake=0,flash=0,overT=0,hi=+(localStorage.getItem('funkenflug.best')||0);
const P={x:.5,vx:0,tx:null,look:0};
let rocks=[],embers=[],parts=[];const bg=[];
for(let i=0;i<70;i++)bg.push({x:Math.random(),y:Math.random(),z:Math.random()*.8+.2});
const keys={};
addEventListener('keydown',e=>{keys[e.key]=true;if(e.key===' '||e.key==='Enter')tap()});
addEventListener('keyup',e=>{keys[e.key]=false});
cv.addEventListener('pointerdown',e=>{e.preventDefault();P.tx=e.clientX/W;tap()});
cv.addEventListener('pointermove',e=>{if(e.buttons||e.pointerType==='touch')P.tx=e.clientX/W});
addEventListener('pointerup',()=>{P.tx=null});
function tap(){if(state==='play'||(state==='over'&&overT<.6))return;score=0;t=0;spawn=.4;rocks=[];embers=[];parts=[];P.x=.5;P.vx=0;state='play';beep(520,.08)}
let ac=null;
function beep(f,d,type,v){try{ac=ac||new AudioContext();const o=ac.createOscillator(),g=ac.createGain();o.type=type||'square';o.frequency.value=f;g.gain.value=v||.04;g.gain.exponentialRampToValueAtTime(.0001,ac.currentTime+d);o.connect(g).connect(ac.destination);o.start();o.stop(ac.currentTime+d)}catch(e){}}
function burst(x,y,n,col,sp){for(let i=0;i<n;i++){const a=Math.random()*6.283,v=(Math.random()*.8+.2)*sp;parts.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:1,col})}}
function py(){return H-Math.max(70,H*.16)}
function update(dt){
  t+=dt;shake=Math.max(0,shake-dt);flash=Math.max(0,flash-dt);
  for(const s of bg){s.y-=dt*.04*s.z;if(s.y<0)s.y+=1}
  for(const p of parts){p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=300*S*dt;p.life-=dt*1.4}
  parts=parts.filter(p=>p.life>0);
  if(state==='over'){overT+=dt;return}
  if(state!=='play')return;
  const r=16*S,Y=py(),dir=(keys.ArrowLeft||keys.a?-1:0)+(keys.ArrowRight||keys.d?1:0);
  const old=P.x;
  if(P.tx!==null)P.x+=(P.tx-P.x)*Math.min(1,dt*14);else{P.vx+=dir*dt*7;P.vx*=Math.pow(.015,dt);P.x+=P.vx*dt}
  P.x=Math.max(r/W,Math.min(1-r/W,P.x));P.look+=((P.x-old)/dt*3-P.look)*Math.min(1,dt*8);
  const lv=1+t/25;spawn-=dt;
  if(spawn<=0){spawn=Math.max(.3,1-t*.018);const w=(38+Math.random()*34)*S;
    rocks.push({x:w/2+Math.random()*(W-w),y:-40*S,w,v:(150+Math.random()*90)*S*lv});
    if(Math.random()<.7)embers.push({x:20*S+Math.random()*(W-40*S),y:-20*S,v:120*S*lv,ph:Math.random()*6})}
  const X=P.x*W;
  for(const k of rocks){k.y+=k.v*dt;if(Math.abs(k.x-X)<k.w*.42+r*.6&&Math.abs(k.y-Y)<k.w*.22+r*.6){die(X,Y);return}}
  for(const e of embers){e.y+=e.v*dt;e.ph+=dt*6;if(!e.got&&Math.hypot(e.x-X,e.y-Y)<r+14*S){e.got=1;score+=10;flash=.12;burst(e.x,e.y,16,'#ffc23a',240*S);beep(880,.07,'triangle',.05)}}
  rocks=rocks.filter(k=>k.y<H+60*S);embers=embers.filter(e=>!e.got&&e.y<H+30*S);
  score+=dt*3;
  if(Math.random()<dt*40)parts.push({x:X+(Math.random()-.5)*r,y:Y+r*.5,vx:(Math.random()-.5)*50*S,vy:(40+Math.random()*80)*S,life:.5,col:'#ffd35c'});
}
function die(x,y){state='over';overT=0;shake=.45;burst(x,y,70,'#ff6a2b',420*S);beep(90,.45,'sawtooth',.07);const s=Math.floor(score);if(s>hi){hi=s;localStorage.setItem('funkenflug.best',String(s))}}
function anvil(x,y,w){const h=w*.42;cx.save();cx.translate(x,y);
  cx.fillStyle='rgba(0,0,0,.35)';cx.beginPath();cx.ellipse(0,h*.75,w*.5,h*.16,0,0,6.283);cx.fill();
  const g=cx.createLinearGradient(0,-h/2,0,h/2);g.addColorStop(0,'#9aa1b5');g.addColorStop(.35,'#5d6377');g.addColorStop(1,'#2c2f3b');cx.fillStyle=g;
  cx.beginPath();cx.moveTo(-w*.5,-h*.5);cx.lineTo(w*.38,-h*.5);cx.quadraticCurveTo(w*.6,-h*.45,w*.62,-h*.12);cx.lineTo(w*.3,-h*.12);cx.lineTo(w*.18,h*.12);cx.lineTo(w*.32,h*.5);cx.lineTo(-w*.32,h*.5);cx.lineTo(-w*.18,h*.12);cx.lineTo(-w*.3,-h*.12);cx.lineTo(-w*.5,-h*.18);cx.closePath();cx.fill();
  cx.fillStyle='rgba(255,255,255,.55)';cx.fillRect(-w*.48,-h*.5,w*.84,Math.max(1.5,h*.06));cx.restore()}
function spark(x,y,r){const g=cx.createRadialGradient(x,y,0,x,y,r*2.6);g.addColorStop(0,'rgba(255,240,180,1)');g.addColorStop(.35,'rgba(255,170,40,.9)');g.addColorStop(1,'rgba(255,80,20,0)');cx.fillStyle=g;cx.beginPath();cx.arc(x,y,r*2.6,0,6.283);cx.fill();
  cx.fillStyle='#fff6d8';cx.beginPath();cx.arc(x,y,r,0,6.283);cx.fill();
  const lx=Math.max(-1,Math.min(1,P.look))*r*.25;cx.fillStyle='#2a1406';
  for(const s of[-1,1]){cx.beginPath();cx.ellipse(x+s*r*.36+lx,y-r*.12,r*.14,r*.24,0,0,6.283);cx.fill()}
  cx.strokeStyle='#2a1406';cx.lineWidth=Math.max(1.5,r*.1);cx.beginPath();cx.arc(x+lx,y+r*.22,r*.22,.2,2.94);cx.stroke()}
function txt(s,x,y,size,col,al){cx.font='900 '+size+'px system-ui,sans-serif';cx.textAlign=al||'center';cx.fillStyle='rgba(0,0,0,.45)';cx.fillText(s,x+2,y+3);cx.fillStyle=col;cx.fillText(s,x,y)}
function draw(){
  cx.save();if(shake>0)cx.translate((Math.random()-.5)*24*shake*S,(Math.random()-.5)*24*shake*S);
  const g=cx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#1a0f2b');g.addColorStop(.7,'#3b1420');g.addColorStop(1,'#6a1f12');cx.fillStyle=g;cx.fillRect(-30,-30,W+60,H+60);
  for(const s of bg){cx.fillStyle='rgba(255,'+(140+s.z*90|0)+',60,'+(s.z*.7)+')';cx.fillRect(s.x*W,s.y*H,s.z*3*S,s.z*3*S)}
  const fl=cx.createRadialGradient(W/2,H+40*S,10,W/2,H+40*S,H*.7);fl.addColorStop(0,'rgba(255,120,30,.55)');fl.addColorStop(1,'rgba(255,120,30,0)');cx.fillStyle=fl;cx.fillRect(0,0,W,H);
  for(const e of embers){const p=1+Math.sin(e.ph)*.2,rr=9*S*p,gg=cx.createRadialGradient(e.x,e.y,0,e.x,e.y,rr*2.4);gg.addColorStop(0,'#fff1b0');gg.addColorStop(.4,'#ffb02e');gg.addColorStop(1,'rgba(255,90,20,0)');cx.fillStyle=gg;cx.beginPath();cx.arc(e.x,e.y,rr*2.4,0,6.283);cx.fill()}
  for(const k of rocks)anvil(k.x,k.y,k.w);
  for(const p of parts){cx.globalAlpha=Math.max(0,p.life);cx.fillStyle=p.col;cx.fillRect(p.x,p.y,3*S,3*S)}cx.globalAlpha=1;
  if(state==='play')spark(P.x*W,py(),16*S);
  cx.restore();
  if(flash>0){cx.fillStyle='rgba(255,220,120,'+flash*1.5+')';cx.fillRect(0,0,W,H)}
  const fs=Math.max(16,22*S);
  if(state==='play'){txt(String(Math.floor(score)),16,fs+12,fs,'#fff3d6','left');txt('Rekord '+hi,W-16,fs+12,fs*.7,'#ffcf7a','right')}
  if(state==='start'){const y=H*.28;txt('FUNKENFLUG',W/2,y,Math.min(W*.12,56*S),'#ffd35c');txt('Weich den Ambossen aus, sammle Glut.',W/2,y+fs*1.7,fs*.72,'#ffe9c4');txt('Ziehen oder ← →',W/2,y+fs*2.8,fs*.72,'#ffe9c4');spark(W/2,y+fs*5.3+Math.sin(t*3)*6*S,16*S);if(Math.sin(t*5)>-.3)txt('Tippen zum Starten',W/2,y+fs*8.2,fs,'#fff')}
  if(state==='over'){txt('VERGLÜHT!',W/2,H*.38,Math.min(W*.12,54*S),'#ff7a3d');txt(Math.floor(score)+' Punkte',W/2,H*.38+fs*1.8,fs,'#fff3d6');txt('Rekord '+hi,W/2,H*.38+fs*3,fs*.8,'#ffcf7a');if(overT>.6&&Math.sin(t*5)>-.3)txt('Tippen für neue Runde',W/2,H*.66,fs*.85,'#fff')}
}
let last=performance.now();
function loop(now){const dt=Math.min(.033,(now-last)/1000);last=now;update(dt);draw();requestAnimationFrame(loop)}
document.addEventListener('visibilitychange',()=>{last=performance.now()});
requestAnimationFrame(loop);
</script></body></html>`
