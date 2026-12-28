Object.assign(IC,{
 sop:'M5 4h14v17H5zM9 2h6v4H9zM8 11l2 2 5-5M8 17h8',
 shift:'M12 3a9 9 0 1 1-9 9 9 9 0 0 1 9-9M12 7v5l4 2',
 qual:'M12 2a6 6 0 1 1 0 12 6 6 0 1 1 0-12M8 13l-2 9 6-4 6 4-2-9M10 8l2 2 3-4',
 triage:'M3 15v-4a9 9 0 0 1 18 0v5h-4v-6h4M3 10h4v6H3zM20 16q0 5-8 5',
 partner:'M9 4a3 3 0 1 1 0 6 3 3 0 0 1 0-6M2 20v-2a7 5 0 0 1 14 0v2M16 4q6 3 0 6M18 14q4 1 4 6',
 measure:'M2 12h5l3-9 4 18 3-9h5',damage:'M4 3h16v18H4zM8 7h8M8 12h5M8 17h8',
 animal:'M6 17q6-12 12 0q1 5-6 3-7 2-6-3M4 9a1.5 2 0 1 0 .1 0M9 4a1.5 2 0 1 0 .1 0M15 4a1.5 2 0 1 0 .1 0M20 9a1.5 2 0 1 0 .1 0'
})
const redo12=[]
function layout12(){
 const fold=document.body.classList.contains('fold12')
 $('fold12').setAttribute('aria-expanded',String(!fold))
 $('fold12').innerHTML=ico(fold?'M4 6h16M4 12h16M4 18h16':'M15 5l-7 7 7 7')+(fold?'Kategorie':'Schowaj kategorie')
 $('fold12').hidden=board||!SRV
 const t=$('tools')
 t.insertAdjacentHTML('afterbegin','<button id="kit12" type="button" aria-label="Przybornik mapy">'+ico('M3 7h18v14H3zM9 7V3h6v4M3 12h18M10 11h4v3h-4z')+'<span>Przybornik</span></button>')
 for(const b of t.querySelectorAll('button[data-a]')){
 const n={newevt:'Zdarzenie',board:'Duża mapa',zin:'Przybliż',zout:'Oddal',all:'Całość',newpt:'Punkt',draw:'Obszar',drawr:'Trasa',mapy:'Warstwy',ruler:'Pomiar'}
 b.insertAdjacentHTML('beforeend','<span>'+n[b.dataset.a]+'</span>')
 b.setAttribute('aria-pressed',String(b.classList.contains('on')))
 }
 const sync=()=>$('kit12').setAttribute('aria-expanded',String(!t.classList.contains('small12')))
 $('kit12').onclick=()=>{t.classList.toggle('small12');sync()};sync()
}
$('fold12').onclick=()=>{
 document.body.classList.toggle('fold12')
 try{localStorage.setItem('oc-fold12',document.body.classList.contains('fold12')?'1':'0')}catch{}
 draw();M?.invalidateSize()
}
try{document.body.classList.toggle('fold12',localStorage.getItem('oc-fold12')==='1')}catch{}
document.addEventListener('keydown',e=>{
 if(!['drawr','ruler','draw'].includes(mode)||e.target.closest('input,textarea,select,dialog,[contenteditable]')||document.querySelector('dialog[open]'))return
 if(e.key==='Escape')setMode('')
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'){e.preventDefault();e.shiftKey?A.redo12():A.back1()}
})
