(()=>{
const key='sokol12-demo-'+MODE
let state
try{state=JSON.parse(localStorage.getItem(key))}catch{}
const save=()=>{try{localStorage.setItem(key,JSON.stringify(state))}catch{}}
const nowISO=()=>day(0,new Date().toTimeString().slice(0,5))
const mine=[],day=(d,t)=>{const a=new Date();a.setDate(a.getDate()+d);return a.toLocaleDateString('sv')+'T'+t}
if(!state){
const data=SEED
data.shift=[{id:'dy1',name:'Dyżur koordynatora',owner:'Wydra 1',start:day(-1,'08:00'),end:day(0,'23:59')}]
data.measure=[{id:'mo1',name:'Punkt pomiarowy A',value:'210',unit:'cm',quality:'Ćwiczenia',time:day(-1,'11:00')}]
data.damage=[{id:'ko1',name:'Wynajem pompy',event:'Ćwiczenia',cost:850}]
data.qual=[{id:'qa1',name:'Pierwsza pomoc',owner:'Wydra 2',expiry:day(10,'12:00').slice(0,10)}]
const unit=data.unit;delete data.unit
state={v:1,unit,data,maps:false}
if(MODE==='Telefon')state={unit,points:data.points,task:data.task,mark:[],maps:false,msg:[{id:'w1',p:'Sztab • Potwierdź odbiór zadania.',st:'Ćwiczenia',ch:''}]}
save()
}
window.DEMO=async(p,b)=>{
if(p==='me')return {name:'Dyżurny',login:'demo',role:'Dowódca',admin:true,ver:'12V DEMO',tr:true}
if(p.startsWith('state?'))return p.split('=')[1]==state.v?null:structuredClone(state)
if(p==='news')return {items:[],src:[]}
if(p==='ops'){
 for(const {k,id,it} of b.ops){
 if(k==='unit'){state.unit=it;continue}
 const rows=state.data[k]??=[]
 const i=rows.findIndex(x=>x.id===id)
 if(i>=0)rows.splice(i,1)
 if(it)rows.splice(Math.max(0,i),0,{...it,id,rv:state.v+1})
 }
 state.v++;save();return {}
}
throw Error('Funkcja wymaga serwera. Tryb ćwiczeń offline.')
}
window.DEMO.reset=()=>{if(confirm('Przywrócić przykładowe dane?')){try{localStorage.removeItem(key)}catch{}location.reload()}}
window.DEMO.tile=()=>L.layerGroup()
window.sim12={state:()=>({joined:true,on:true,q:0,v:state,errs:[],share:false}),put(x){
if(x.k==='task'){let t=state.task.find(y=>y.id===x.task);if(t)t.st=x.st;if(x.st==='Wykonane')state.task=state.task.filter(y=>y!==t)}
else if(x.k==='mark')state.mark.push({...x,lat:x.lat??x.la,lng:x.lng??x.lo})
else if(x.k==='markx')state.mark=state.mark.filter(y=>y.id!==x.task)
else if(x.k==='occ'){let p=state.points.find(y=>y.id===x.point);if(p)p.occ=x.occ}
else if(x.k==='sosx')state.sos=null
else if(x.k==='sos')state.sos={ack:true,t:Date.now()}
else if(x.k!=='nopos')state.msg.push({id:x.id,mine:true,p:x.text||x.item||x.k,st:'Zapis lokalny • ćwiczenia',ch:x.to||''})
save()
},share(){},locate(){},dial(){},mic(){},cam(){},leave:window.DEMO.reset}
document.getElementById('reset12').onclick=window.DEMO.reset
})()
