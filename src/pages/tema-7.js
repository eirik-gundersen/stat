{
const $=id=>document.getElementById(id);
const fmt=(x,d=2)=>x.toFixed(d).replace('.',',');
const svg=$('clt'),M=4000;
let seed=7,means=[];
const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
function sim(){
  const n=Number($('cn').value);means=new Array(M);
  for(let j=0;j<M;j++){let s=0;for(let i=0;i<n;i++)s+=-Math.log(1-rnd());means[j]=s/n;}
  draw();
}
function draw(){
  const n=Number($('cn').value);
  $('cnO').textContent=n;$('nV').textContent=n;
  const m=means.reduce((a,b)=>a+b,0)/M,sd=Math.sqrt(means.reduce((a,b)=>a+(b-m)**2,0)/(M-1));
  $('mV').textContent=fmt(m);$('sV').textContent=fmt(sd);
  const W=svg.clientWidth,H=svg.clientHeight,L=8,R=8,T=12,B=28;
  const x0=0,x1=n===1?5:Math.min(5,1+4.5/Math.sqrt(n)),lo=Math.max(0,n===1?0:1-4.5/Math.sqrt(n));
  const K=32,bw=(x1-lo)/K,cnt=new Array(K).fill(0);
  means.forEach(v=>{const k=Math.floor((v-lo)/bw);if(k>=0&&k<K)cnt[k]++;});
  const dens=cnt.map(c=>c/(M*bw));
  const npdf=x=>Math.sqrt(n/(2*Math.PI))*Math.exp(-n*(x-1)**2/2);
  const ymax=Math.max(...dens,npdf(1))*1.08;
  const X=x=>L+(x-lo)/(x1-lo)*(W-L-R),Y=v=>H-B-v/ymax*(H-B-T);
  let h='';
  dens.forEach((d,k)=>{const xa=X(lo+k*bw),xb=X(lo+(k+1)*bw);h+='<rect x="'+(xa+1).toFixed(1)+'" y="'+Y(d).toFixed(1)+'" width="'+Math.max(0,xb-xa-2).toFixed(1)+'" height="'+(Y(0)-Y(d)).toFixed(1)+'" fill="color-mix(in srgb,var(--acc) 30%,transparent)"/>';});
  let pts=[];for(let i=0;i<=160;i++){const x=lo+(x1-lo)*i/160;pts.push(X(x).toFixed(1)+','+Y(npdf(x)).toFixed(1));}
  h+='<polyline points="'+pts.join(' ')+'" fill="none" stroke="var(--ink)" stroke-width="2"/>';
  h+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+Y(0)+'" y2="'+Y(0)+'" stroke="var(--mute)" opacity=".5"/>';
  const step=(x1-lo)>3?1:(x1-lo)>1.2?0.5:0.25;
  for(let v=Math.ceil(lo/step)*step;v<=x1+1e-9;v+=step)h+='<text x="'+X(v)+'" y="'+(H-8)+'" text-anchor="middle">'+fmt(v,step<1?2:0)+'</text>';
  svg.innerHTML=h;
}
$('cn').addEventListener('input',sim);
$('cnew').addEventListener('click',()=>{seed=(seed*48271)%2147483647||7;sim();});
const ro=new ResizeObserver(()=>{if(means.length)draw();});ro.observe(svg);sim();
}
