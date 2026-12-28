from pathlib import Path
import zipfile,shutil
p=Path('work/serwer')
def sub(file,a,b):
 f=p/file
 s=f.read_text()
 assert s.count(a)==1,a
 f.write_text(s.replace(a,b))
shutil.copy('patch/local.go',p/'local.go')
sub('store.go','type User struct {','type User struct {\n Desktop12 bool `json:"desktop12,omitempty"`')
sub('main.go','"0.9.1"','"12V-RC1"')
sub('main.go','h("POST /api/setup"','h("POST /api/desktop", open, a.desktop)\n h("POST /api/setup"')
sub('main.go','u.Hash, u.NewPass, u.TOTP','u.Desktop12=false\n  u.Hash, u.NewPass, u.TOTP')
sub('web/app.js','if(m.need)return gate(m.need)',"""if(startTok&&(m.need==='setup'||m.need==='login')){
 const token=startTok;startTok=''
 try{await api('desktop',{token});m=await api('me')}catch{startTok=token}
}if(m.need)return gate(m.need)""")
sub('web/app.js','const list=k=>`',Path('patch/panel.js').read_text()+'\nconst list=k=>`${ocPanel(k)}')
for file in ['index.html','t.html']:
 f=p/'web'/file
 s=f.read_text()
 sub('web/'+file,s[s.index('<title>'):s.index('</title>')],'<title>SOKÓŁ – Pełna Ochrona Cywilna 12V TEST')
sub('web/t.html','<div id="ost">','<div id="oc12status" role="status" style="padding:10px;border-left:4px solid currentColor"></div><div id="ost">')
sub('web/tel.js','function tick(){S=N.state();',"""let offlineSince=0
function tick(){S=N.state();
 if(S.on)offlineSince=0;else if(!offlineSince)offlineSince=Date.now()
 const status12=$('oc12status')
 if(status12){
 const txt='12V TEST • '+(S.on?'Online':'Offline '+Math.floor((Date.now()-offlineSince)/60000)+' min')+' • W kolejce: '+(S.q??'—')+(S.q?' • Nie wylogowuj się':'')
 if(status12.textContent!==txt)status12.textContent=txt
 }""")
f=p/'../instalator/installer-test.go'
f.write_text(f.read_text().replace('0.9.1','12V-RC1').replace('testowy x86','testowy CCTVG'))
with zipfile.ZipFile(p/'web/ochrona-cywilna.apk') as z, zipfile.ZipFile('unsigned.apk','w') as w:
 for i in z.infolist():
  if i.filename.startswith('META-INF/'):continue
  b=(p/'web'/Path(i.filename).name).read_bytes() if i.filename in ('assets/tel.js','assets/t.html') else z.read(i)
  w.writestr(i,b)
