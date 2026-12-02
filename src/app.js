{
const $=s=>document.querySelector(s);
const $$=s=>[...document.querySelectorAll(s)];
const get=(k,d)=>{try{const v=localStorage.getItem(k);return v===null?d:JSON.parse(v);}catch(e){return d;}};
const put=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}};
const KEY='tma4245-kort';
let known=get(KEY,{})||{};

/* status-prikker i sidemenyen */
function dots(){
  $$('.nav a[data-topic]').forEach(a=>{
    const t=a.dataset.topic,n=Number(a.dataset.cards||0),d=a.querySelector('.dot');
    if(!d||!n)return;
    const k=Object.keys(known).filter(x=>x.startsWith('t'+t+'-')).length;
    d.className='dot'+(k>=n?' full':k>0?' half':'');
    d.title=k+' av '+n+' kort';
  });
}
dots();

/* husk-notat */
const husk=$('#husk');
if(husk){husk.value=get('tma4245-husk','');husk.addEventListener('input',()=>put('tma4245-husk',husk.value));}

/* meny på mobil */
const mb=$('#menuBtn');
if(mb){
  mb.addEventListener('click',()=>{const on=document.body.classList.toggle('menu');mb.setAttribute('aria-expanded',on);});
  document.addEventListener('click',e=>{if(document.body.classList.contains('menu')&&!e.target.closest('.side')&&e.target!==mb){document.body.classList.remove('menu');mb.setAttribute('aria-expanded','false');}});
}

/* sist besøkte tema */
const here=document.body.dataset.topic;
if(here)put('tma4245-sist',here);
const cont=$('#fortsett');
if(cont){const s=get('tma4245-sist',null);if(s&&document.querySelector('.rows a[data-topic="'+s+'"]')){cont.href=document.querySelector('.rows a[data-topic="'+s+'"]').getAttribute('href');cont.textContent='Fortsett med tema '+s;}}

/* søk på forsiden */
const sok=$('#sok');
if(sok){
  const run=()=>{const q=sok.value.trim().toLowerCase();$$('.rows li').forEach(li=>{li.hidden=q&&!li.dataset.k.toLowerCase().includes(q);});};
  sok.addEventListener('input',run);
  if(location.hash==='#sok')sok.focus();
}

/* kopier kontekst */
const ctx=$('#ctx');
if(ctx){ctx.addEventListener('click',()=>{
  const t=$('#ctxText').textContent.trim();
  const lab=ctx.querySelector('span');const old=lab.textContent;
  const done=m=>{lab.textContent=m;setTimeout(()=>{lab.textContent=old;},1800);};
  try{navigator.clipboard.writeText(t).then(()=>done('Kopiert'),()=>done('Kunne ikke kopiere'));}catch(e){done('Kunne ikke kopiere');}
});}

/* kopier kode */
$$('.copycode').forEach(b=>b.addEventListener('click',()=>{
  const t=document.getElementById(b.dataset.for).textContent;
  const done=m=>{b.textContent=m;setTimeout(()=>{b.textContent='Kopier';},1500);};
  try{navigator.clipboard.writeText(t).then(()=>done('Kopiert'),()=>done('Marker og kopier'));}catch(e){done('Marker og kopier');}
}));

/* flashcards: ett kort om gangen */
$$('.deck').forEach(deck=>{
  const cards=[...deck.querySelectorAll('.fc')];
  if(!cards.length)return;
  let i=0;
  const pos=deck.querySelector('.pos'),cnt=deck.querySelector('.cnt'),show=deck.querySelector('.show');
  function paint(){
    cards.forEach((c,j)=>{c.classList.toggle('cur',j===i);c.classList.toggle('known',!!known[c.dataset.id]);});
    deck.classList.remove('open');show.textContent='Vis svar';
    pos.textContent='Kort '+(i+1)+' av '+cards.length;
    cnt.textContent=cards.filter(c=>known[c.dataset.id]).length+' av '+cards.length+' kan du';
  }
  const step=d=>{i=(i+d+cards.length)%cards.length;paint();};
  deck.addEventListener('click',e=>{
    const b=e.target.closest('button');if(!b)return;
    const a=b.dataset.a,id=cards[i].dataset.id;
    if(a==='show'){const on=deck.classList.toggle('open');show.textContent=on?'Skjul svar':'Vis svar';}
    else if(a==='yes'){known[id]=1;put(KEY,known);dots();step(1);}
    else if(a==='no'){delete known[id];put(KEY,known);dots();step(1);}
    else if(a==='prev')step(-1);
    else if(a==='next')step(1);
  });
  paint();
});
}
