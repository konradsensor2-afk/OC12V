const test=require('node:test'),assert=require('node:assert/strict')
const fs=require('node:fs')
test('Android — licznik offline i kolejka',()=>{
 const js=fs.readFileSync('work/serwer/web/tel.js','utf8')
 const status={}
 const code=js.slice(js.indexOf('let offlineSince=0'),js.indexOf('if(S.v)V=S.v;',js.indexOf('let offlineSince=0')))
 const tick=Function('N','$','let S;'+code+'}return tick')({state:()=>({on:false,q:3})},()=>status)
 tick()
 assert.match(status.textContent,/Offline.*3.*Nie wylogowuj/)
})
