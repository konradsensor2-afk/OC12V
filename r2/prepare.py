from pathlib import Path as P
import re,shutil
def change(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
p=P('work/android/Rdzen.java')
s=p.read_text()
change('private final File plik;', 'private final File plik;\n    private boolean locked;')
change('"stan.json"','"stan12.bin"')
change('czytaj(new FileInputStream(plik), 64 << 20)','Vault.open(czytaj(new FileInputStream(plik), (64 << 20)+32))')
change('// pierwsze uruchomienie','if(plik.exists()){locked=true;blad("Nie można odczytać danych. Zapis zablokowany. Nie usuwaj aplikacji.");}')
change('FileOutputStream f = new FileOutputStream(t);','''if(locked)throw new IOException("Blokada zapisu");
            byte[] data=Vault.seal(o.toString().getBytes("UTF-8"));
            try(FileOutputStream f = new FileOutputStream(t)){''')
change('f.write(o.toString().getBytes("UTF-8"));','f.write(data);')
change('f.close();','}')
p.write_text(s)
p=P('work/serwer/phones.go')
s=p.read_text()
change('Seen   []string `json:"seen"`','Accepted12 []string `json:"accepted12,omitempty"`\n Seen   []string `json:"seen"`')
change('errs, ch, old, od, osn, ol, op :=','prev12 := p.Accepted12\n errs, ch, old, od, osn, ol, op :=')
change('if e := a.telItem(p, x, when(x.T)); e != "" {\n\t\t\terrs[x.ID] = e\n\t\t}', '''if e := a.telItem(p, x, when(x.T)); e != "" {
            errs[x.ID] = e
        } else {
            p.Accepted12 = append(p.Accepted12,x.ID)
            if len(p.Accepted12)>100 { p.Accepted12=append([]string(nil),p.Accepted12[len(p.Accepted12)-100:]...) }
        }''')
change('p.Login, p.Pass = ol, op','p.Accepted12 = prev12\n            p.Login, p.Pass = ol, op')
change('o["err"], o["now"] = errs, now','o["err"], o["now"] = errs, now\n    o["ack12"]=append([]string{},p.Accepted12...)')
p.write_text(s)
p=P('work/serwer/web/tel.js')
s=p.read_text()
change("toast(S.on?'Wysłano: '+t.trim():'Zapisane. Wyślę, gdy wróci łączność.')","toast('Meldunek oczekuje na potwierdzenie')")
change('if(t)rapW(t());return N0(x)',"""if(t)rapW('Zlecono • '+t());const ret=N0(x);if(['msg','req','awar'].includes(x.k))pending12.set(x.id,x.k);return ret""")
s=re.sub(r"czeka\('Awaria: '.*?\);N.put","N.put",s)
s=re.sub(r"czeka\('Zapotrzebowanie: '.*?\);const g=","const g=",s)
s=s.replace("czeka('Raport dzienny');","")
i=s.index('let wDrodze=');j=s.index('const done=',i)
s=s[:i]+"""const pending12=new Map()
function dostarczone(){
 if(!S.joined){pending12.clear();return}
 if(!S.on||!Array.isArray(V.ack12))return
 for(const id of V.ack12)if(pending12.delete(id))powiad('Serwer przyjął zgłoszenie • '+id.slice(-6),1,'','za')
}
"""+s[j:]
s=s.replace('WYSŁANO SOS','SOS w kolejce').replace('Wysłano zdjęcie','Zdjęcie').replace('Wysłano wiadomość głosową','Wiadomość głosowa')
change("'12V TEST • '","'12V R2 TEST • '")
change("+(S.q?' • Nie wylogowuj się':'')","+(S.q?' • Nie wylogowuj się':'')+(pending12.size?' • Bez potwierdzenia: '+pending12.size:'')")
p.write_text(s)
shutil.copy('work/serwer/web/ikona.ico','decoded/assets/ikona.ico')
for name in ['tel.js','t.html']:shutil.copy('work/serwer/web/'+name,'decoded/assets/'+name)
p=P('decoded/AndroidManifest.xml')
s=p.read_text()
change('package="org.konradszewcctvg.oc"','package="org.konradszewcctvg.oc.test12"')
s=s.replace('android:name=".','android:name="org.konradszewcctvg.oc.').replace('Ochrona Cywilna','Sokół OC 12V R2 TEST')
p.write_text(s)
p=P('decoded/apktool.yml')
s=p.read_text()
s=re.sub(r'versionCode:.*',"versionCode: '12002'",s)
s=re.sub(r'versionName:.*',"versionName: 12V-R2-TEST",s)
p.write_text(s)
