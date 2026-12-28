const test=require('node:test'),assert=require('node:assert/strict')
const s=require('fs').readFileSync('work/serwer/web/tel.js','utf8')
test('Potwierdzenie tylko zgodnego ID, raz',()=>{
const v={ack12:['wrong']},state={joined:true,on:true},log=[]
const run=Function('S','V','powiad',s.slice(s.indexOf('const pending12='),s.indexOf('const done=',s.indexOf('const pending12=')))+";pending12.set('id1','msg');return dostarczone")(state,v,t=>log.push(t))
run();assert.equal(log.length,0);state.on=false;v.ack12=['id1'];run();assert.equal(log.length,0);state.on=true;run();run();assert.equal(log.length,1)
})
test('Brak potwierdzenia po samym wysłaniu',()=>assert.ok(!s.includes("toast(S.on?'Wysłano:")&&!s.includes("czeka(")))
