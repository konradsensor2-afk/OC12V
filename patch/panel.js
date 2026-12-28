function ocReport(k,rows,now,limit=12,age=60){
 const out=[]
 const hour=3600000
 function date(v){
  const m=/^(\d{4})-(\d\d)-(\d\d)(?:[ T](\d\d):(\d\d))?$/.exec(String(v||'').trim())
  if(!m)return NaN
  const d=new Date(+m[1],m[2]-1,+m[3],+m[4]||0,+m[5]||0)
  return d.getFullYear()==m[1]&&d.getMonth()+1==m[2]&&d.getDate()==m[3]&&d.getHours()==(+m[4]||0)&&d.getMinutes()==(+m[5]||0)?+d:NaN
 }
 const groups=new Map()
 const norm=v=>String(v||'').toLowerCase().trim().replace(/\s+/g,' ')
 let active=0,planned=0
 for(const x of rows){
  const flag=s=>out.push(x.name+' — '+s)
  if(k==='shift'){
   const a=date(x.start),b=x.end?date(x.end):Infinity
   if(!(a<b)){flag('sprawdź daty dyżuru');continue}
   if(b<=now||a>now+72*hour)continue
   if(a<=now)active++;else planned++
   if(!norm(x.backup)||norm(x.backup)===norm(x.owner))flag('brak zastępcy')
   if(now-a>=limit*hour)flag('dyżur trwa co najmniej '+limit+' h')
  }
  if(k==='qual'){
   const d=new Date(date(x.expiry));d.setDate(d.getDate()+1)
   if(isNaN(+d))flag('sprawdź termin')
   else if(d<=now)flag('po terminie')
   else if(d<=now+30*24*hour)flag('ważność do '+x.expiry)
  }
  if(k==='measure'){
   const t=date(x.time)
   if(!Number.isFinite(t)||t>now)flag('sprawdź czas pomiaru')
   else if(now-t>=age*60000)flag('pomiar nieaktualny')
   if(!x.quality||!x.unit)flag('brak jakości lub jednostki')
  }
  if(k==='damage'){
   const key=String(x.event||'Bez zdarzenia')
   const n=Number(String(x.cost).replace(',','.'))
   if(x.cost==null||String(x.cost).trim()===''||!Number.isFinite(n)||n<0){flag('sprawdź koszt');continue}
   groups.set(key,(groups.get(key)||0)+Math.round(n*100))
  }
  if(k==='triage'&&norm(x.place)&&Number.isFinite(date(x.time))){
   const key=JSON.stringify([norm(x.place),norm(x.name)])
   if(!groups.has(key))groups.set(key,[])
   groups.get(key).push(date(x.time))
  }
 }
 if(k==='shift')out.unshift('Teraz: '+active+' • Początek w ciągu 72 h: '+planned)
 if(k==='damage'){
  const money=n=>(n/100).toLocaleString('pl-PL',{style:'currency',currency:'PLN'})
  for(const [key,n] of groups)out.push(key+' — '+money(n))
  out.unshift('Suma poprawnych wpisów: '+money([...groups.values()].reduce((a,b)=>a+b,0)))
 }
 if(k==='triage')for(const [key,t] of groups){
  t.sort((a,b)=>a-b)
  if(t.some((v,i)=>i&&v-t[i-1]<=900000))out.push('Możliwy duplikat do sprawdzenia • '+JSON.parse(key).join(' • '))
 }
 return out
}
function ocPanel(k){
 if(!['shift','measure','qual','damage','triage'].includes(k))return ''
 const setting=(key,d)=>{try{return Number(localStorage.getItem('oc12-'+key))||d}catch{return d}}
 const field=(id,label,d)=>'<label>'+label+' <input type="number" min="1" max="1440" id="oc12-'+id+'" value="'+setting(id,d)+'"></label>'
 const control=k==='shift'?field('shift','Próg dyżuru (h)',12):k==='measure'?field('measure','Ważność pomiaru (min)',60):''
 const lines=ocReport(k,D[k],Date.now(),setting('shift',12),setting('measure',60))
 return '<div class="card"><h2>12V • Przegląd rejestru</h2>'+control+(k==='damage'?'':'<p>Format daty RRRR-MM-DD'+(k==='qual'?'':' GG:MM')+' • czas lokalny</p>')+'<ul>'+lines.map(s=>'<li>'+esc(s)+'</li>').join('')+'</ul><button id="oc12-refresh">Przelicz</button></div>'
}
document.addEventListener('click',e=>{
 if(e.target.id!=='oc12-refresh')return
 const input=document.getElementById('oc12-'+tab)
 if(input){if(!input.reportValidity()||!input.value)return
 try{localStorage.setItem(input.id,input.value)}catch{return toast('Nie zapisano progu')}}
 e.target.parentNode.outerHTML=ocPanel(tab)
})
