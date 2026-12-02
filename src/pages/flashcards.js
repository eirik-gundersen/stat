{
const KEY='tma4245-kort';
const get=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'{}')||{};}catch(e){return {};}};
const put=v=>{try{localStorage.setItem(KEY,JSON.stringify(v));}catch(e){}};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const NAMES={teori:'Teori',forklaring:'Forklaring',formel:'Formel'};
const deck=$('.deck.free'),all=[...deck.querySelectorAll('.fc')];
let known=get(),order=all.slice(),i=0,topic='alle',type='alle',only=false;

function list(){return order.filter(c=>(topic==='alle'||c.dataset.topic===topic)&&(type==='alle'||c.dataset.type===type)&&(!only||!known[c.dataset.id]));}

function progress(){
  const k=all.filter(c=>known[c.dataset.id]).length;
  $('#tot').textContent=k;$('#totBar').style.width=(k/all.length*100)+'%';
  ['teori','forklaring','formel'].forEach(t=>{const cs=all.filter(c=>c.dataset.type===t);$('#ty-'+t).textContent=cs.filter(c=>known[c.dataset.id]).length+'/'+cs.length;});
  $$('.prog li').forEach(li=>{const cs=all.filter(c=>c.dataset.topic===li.dataset.topic),kk=cs.filter(c=>known[c.dataset.id]).length;
    li.querySelector('.cnt').textContent=kk+'/'+cs.length;li.querySelector('.bar>span').style.width=(kk/cs.length*100)+'%';li.classList.toggle('done',kk===cs.length);});
  if(window.tmaDots)window.tmaDots();
}

function paint(){
  const L=list(),show=deck.querySelector('.show'),acts=deck.querySelector('.acts'),empty=deck.querySelector('.empty');
  all.forEach(c=>c.classList.remove('cur'));
  deck.classList.remove('open');show.textContent='Vis svar';
  if(!L.length){empty.hidden=false;acts.hidden=true;deck.querySelector('.pos').textContent='';deck.querySelector('.cnt2').textContent='';return;}
  empty.hidden=true;acts.hidden=false;
  if(i>=L.length)i=0;if(i<0)i=L.length-1;
  const c=L[i];c.classList.add('cur');c.classList.toggle('known',!!known[c.dataset.id]);
  deck.querySelector('.pos').innerHTML='<span class="tag">'+(NAMES[c.dataset.type]||'')+'</span> · '+c.dataset.tn+' · kort '+(i+1)+' av '+L.length;
  deck.querySelector('.cnt2').textContent=L.filter(x=>known[x.dataset.id]).length+' kan du';
}

deck.addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b)return;
  const L=list();if(!L.length)return;const id=L[i].dataset.id;
  if(b.dataset.a==='show'){const on=deck.classList.toggle('open');b.textContent=on?'Skjul svar':'Vis svar';return;}
  if(b.dataset.a==='yes'){known[id]=1;put(known);if(!only)i++;}
  else if(b.dataset.a==='no'){delete known[id];put(known);i++;}
  else if(b.dataset.a==='prev')i--;
  else if(b.dataset.a==='next')i++;
  progress();paint();
});

$('#sel').addEventListener('change',e=>{topic=e.target.value;i=0;paint();});
$('#only').addEventListener('change',e=>{only=e.target.checked;i=0;paint();});
$('#tyf').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
  $$('#tyf button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));type=b.dataset.f;i=0;paint();});
$('#shuf').addEventListener('click',()=>{order=all.slice();for(let j=order.length-1;j>0;j--){const r=Math.floor(Math.random()*(j+1));[order[j],order[r]]=[order[r],order[j]];}i=0;paint();});
$$('.prog [data-go]').forEach(b=>b.addEventListener('click',()=>{topic=b.dataset.go;$('#sel').value=topic;i=0;paint();$('#ov').scrollIntoView({behavior:'smooth'});}));

const rs=$('#reset');let armed=false;
rs.addEventListener('click',()=>{
  if(!armed){armed=true;rs.textContent='Sikker? Trykk igjen for å nullstille';setTimeout(()=>{armed=false;rs.textContent='Nullstill all fremgang';},4000);return;}
  known={};put(known);armed=false;rs.textContent='Nullstill all fremgang';progress();paint();
});

function act(a){deck.querySelector('[data-a="'+a+'"]').click();}
document.addEventListener('keydown',e=>{
  if(e.target.closest('input,select,textarea')||e.metaKey||e.ctrlKey||e.altKey)return;
  const k=e.key.toLowerCase();
  if(k===' '){e.preventDefault();if(deck.classList.contains('open'))act('next');else act('show');}
  else if(k==='arrowright'){e.preventDefault();act('next');}
  else if(k==='arrowleft'){e.preventDefault();act('prev');}
  else if(k==='k'){act('yes');}
  else if(k==='ø'||k==='o'){act('no');}
});
/* fokus tilbake til siden, så tastene virker etter klikk */
deck.addEventListener('click',e=>{if(e.target.closest('button'))e.target.closest('button').blur();});
$('#sel').addEventListener('change',e=>e.target.blur());
$('#only').addEventListener('change',e=>e.target.blur());

const h=location.hash.match(/^#t(\w+)$/);
if(h&&all.some(c=>c.dataset.topic===h[1])){topic=h[1];$('#sel').value=topic;}
progress();paint();
}
