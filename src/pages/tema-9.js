{
const $=id=>document.getElementById(id);
const svg=$('ci'),MU=5,SIG=2,K=40,LV=[[0.90,1.645,'90 %'],[0.95,1.96,'95 %'],[0.99,2.576,'99 %']];
let seed=11,data=[];
const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
const gauss=()=>{const u=rnd()||1e-9,v=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);};
function sim(){const n=Number($('ns').value);data=[];for(let k=0;k<K;k++){let s=0;for(let i=0;i<n;i++)s+=MU+SIG*gauss();data.push(s/n);}draw();}
function draw(){
  const n=Number($('ns').value),lv=LV[Number($('cl').value)];
  $('nsO').textContent=n;$('clO').textContent=lv[2];
  const h=lv[1]*SIG/Math.sqrt(n);
  const W=svg.clientWidth,H=svg.clientHeight,L=10,R=10,T=10,B=26;
  const x0=MU-3.2,x1=MU+3.2,X=x=>L+(Math.min(Math.max(x,x0),x1)-x0)/(x1-x0)*(W-L-R);
  const dy=(H-T-B)/K;let hits=0,s='';
  data.forEach((m,k)=>{const ok=m-h<=MU&&MU<=m+h;if(ok)hits++;const y=T+dy*(k+.5);
    s+='<line x1="'+X(m-h).toFixed(1)+'" x2="'+X(m+h).toFixed(1)+'" y1="'+y.toFixed(1)+'" y2="'+y.toFixed(1)+'" stroke="'+(ok?'var(--ink)':'var(--acc)')+'" stroke-width="'+(ok?2:3)+'" stroke-linecap="round"/>';
    s+='<circle cx="'+X(m).toFixed(1)+'" cy="'+y.toFixed(1)+'" r="2.5" fill="'+(ok?'var(--ink)':'var(--acc)')+'"/>';});
  s='<line x1="'+X(MU)+'" x2="'+X(MU)+'" y1="'+(T-4)+'" y2="'+(H-B+4)+'" stroke="var(--mute)" stroke-dasharray="4 4"/>'+s;
  for(let v=2;v<=8;v++)s+='<text x="'+X(v)+'" y="'+(H-6)+'" text-anchor="middle">'+v+'</text>';
  svg.innerHTML=s;
  $('hit').textContent=hits;$('pct').textContent=Math.round(hits/K*100)+' %';
}
$('ns').addEventListener('input',sim);$('cl').addEventListener('input',draw);
$('again').addEventListener('click',()=>{seed=(seed*48271)%2147483647||11;sim();});
const ro=new ResizeObserver(()=>{if(data.length)draw();});ro.observe(svg);sim();
}
