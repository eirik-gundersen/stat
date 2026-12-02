{
const $=id=>document.getElementById(id);
const fmt=(x,d=3)=>x.toFixed(d).replace('.',',').replace('-','−');
function Phi(z){const t=1/(1+0.3275911*Math.abs(z)/Math.SQRT2);const y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-(z*z)/2);return z>=0?(1+y)/2:(1-y)/2;}
const MU0=2.5,SIG=0.5,svg=$('svg');
function draw(){
  const mu=Number($('mu').value),n=Number($('n').value),k=Number($('k').value);
  $('muO').textContent=fmt(mu,2);$('nO').textContent=n;$('kO').textContent=fmt(k,2);
  const sd=SIG/Math.sqrt(n),xc=MU0+k*sd,a=Phi(k),pow=Phi((xc-mu)/sd);
  $('oA').textContent=fmt(a);$('oP').textContent=fmt(pow);$('oB').textContent=mu>=MU0?'–':fmt(1-pow);
  const W=svg.clientWidth,H=svg.clientHeight,L=8,R=8,T=58,B=30;
  const x0=Math.min(MU0,mu)-3.6*sd,x1=Math.max(MU0,mu)+3.6*sd;
  const X=x=>L+(x-x0)/(x1-x0)*(W-L-R);
  const peak=1/(sd*Math.sqrt(2*Math.PI)),Y=v=>H-B-v/peak*(H-B-T);
  const pdf=(x,m)=>Math.exp(-((x-m)**2)/(2*sd*sd))/(sd*Math.sqrt(2*Math.PI));
  const pts=(m,f,t)=>{const s=[],st=(t-f)/120;for(let x=f;x<=t+1e-12;x+=st)s.push(X(x).toFixed(1)+','+Y(pdf(x,m)).toFixed(1));return s;};
  const area=(m,f,t)=>t<=f?'':'M'+X(f).toFixed(1)+','+Y(0)+' L'+pts(m,f,t).join(' L')+' L'+X(t).toFixed(1)+','+Y(0)+'Z';
  const c=Math.min(Math.max(xc,x0),x1);
  let h='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+Y(0)+'" y2="'+Y(0)+'" stroke="var(--mute)" opacity=".5"/>';
  if(mu<MU0)h+='<path d="'+area(mu,c,x1)+'" fill="color-mix(in srgb,var(--acc) 22%,transparent)"/>';
  h+='<path d="'+area(MU0,x0,c)+'" fill="color-mix(in srgb,var(--acc) 65%,transparent)"/>';
  h+='<polyline points="'+pts(MU0,x0,x1).join(' ')+'" fill="none" stroke="var(--mute)" stroke-width="2"/>';
  h+='<polyline points="'+pts(mu,x0,x1).join(' ')+'" fill="none" stroke="var(--acc)" stroke-width="3"/>';
  h+='<line x1="'+X(c)+'" x2="'+X(c)+'" y1="8" y2="'+Y(0)+'" stroke="var(--ink)" stroke-width="1.5" stroke-dasharray="4 4"/>';
  h+='<text x="'+(X(c)-6)+'" y="20" text-anchor="end">← forkast</text><text x="'+(X(c)+6)+'" y="20">behold →</text>';
  const st=sd>0.06?0.1:0.05,every=W<520?2:1;let i=0;
  for(let v=Math.ceil(x0/st)*st;v<=x1;v+=st,i++){if(i%every)continue;h+='<text x="'+X(v)+'" y="'+(H-8)+'" text-anchor="middle">'+fmt(v,2)+'</text>';}
  const close=Math.abs(mu-MU0)<1.3*sd;
  h+='<text x="'+X(MU0)+'" y="'+(Y(peak)-8)+'" text-anchor="'+(close?'start':'middle')+'">H₀: μ = 2,5</text>';
  if(!close)h+='<text x="'+X(mu)+'" y="'+(Y(peak)-8)+'" text-anchor="middle" style="fill:var(--acc)">sann μ</text>';
  svg.innerHTML=h;
}
['mu','n','k'].forEach(id=>$(id).addEventListener('input',draw));
$('reset').addEventListener('click',()=>{$('mu').value=2.2;$('n').value=30;$('k').value=-2;draw();});
const ro=new ResizeObserver(draw);ro.observe(svg);draw();
}
