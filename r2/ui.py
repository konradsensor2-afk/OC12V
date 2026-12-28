from pathlib import Path as P
w=P('work/serwer/web')
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
name='Sokół Ochrona Cywilna 12V'
for fn in ['index.html','t.html']:
 p=w/fn;s=p.read_text()
 sub('<title>SOKÓŁ – Pełna Ochrona Cywilna 12V TEST</title>','<title>'+name+'</title>')
 if fn=='index.html':
  sub('<b>Sokół Ochrona Cywilna</b>','<b>'+name+'</b>')
  sub('<div id="side"','<button id="fold12" aria-controls="side" hidden></button><div id="side"')
  css=P('r2/ui.css').read_text()
 else:
  css="""#sketch12{position:absolute;z-index:502;left:8px;top:calc(65px + env(safe-area-inset-top));display:grid;grid-template-columns:repeat(3,68px);gap:3px;pointer-events:none}#sketch12 button,#sketch12 small{background:#102e48ee;border:1px solid #78adce;color:white;border-radius:7px;min-height:44px;padding:3px;pointer-events:auto;font:600 13px sans-serif}#sketch12 svg{display:block;width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;margin:auto}#sketch12 button[aria-pressed=true]{background:#ffd264;color:#102e48}#sketch12 button:disabled{opacity:.55}#sketch12 small{grid-column:1/-1;min-height:0;width:max-content}.knob12{background:white;border:3px solid #006caa;border-radius:50%}"""
 sub('</head>','<style>'+css+'</style></head>')
 p.write_text(s)
p=w/'app.js';s=p.read_text()
sub('function draw(){',P('r2/desktop.js').read_text()+'\nfunction draw(){')
sub("if(tab=='siec'&&SR){const k=$('kl');","layout12();if(tab=='siec'&&SR){const k=$('kl');")
sub('mode=m;pts=[];',"""if(pts.length&&m&&m!==mode&&!confirm('Rozpocząć nowy szkic bez zapisania poprzedniego?'))return;
redo12.length=0;mode=m;pts=[];""")
sub('if(mode){pts.push','if(mode){redo12.length=0;pts.push')
sub('back1(){pts.pop();hint();marks()}',"back1(){if(pts.length)redo12.push(pts.pop());hint();marks()},redo12(){if(redo12.length)pts.push(redo12.pop());hint();marks()}")
sub('h.hidden=!mode;h.innerHTML',"""if(redo12.length&&['draw','drawr','ruler'].includes(mode))b+='<button class="g" data-a="redo12">Ponów</button>';h.hidden=!mode;h.innerHTML""")
sub("pts.forEach(p=>L.circleMarker(p,{renderer:M.svg,radius:6,color:'#3d5472',fillColor:'#fff',fillOpacity:1,interactive:false}).addTo(g))","""pts.forEach((v,i)=>L.marker(v,{draggable:true,icon:L.divIcon({className:'knob12',iconSize:[16,16]})}).on('dragend',e=>{const p=e.target.getLatLng();pts[i]=[+p.lat.toFixed(5),+p.lng.toFixed(5)];redo12.length=0;hint();marks()}).addTo(g))""")
p.write_text(s)
p=w/'tel.js';s=p.read_text()
sub('async function map(){',P('r2/mobile.js').read_text()+'\nasync function map(){')
sub("M.on('zoomend',base)","pencil12();M.on('zoomend',base)")
s=s.replace('12V R2 TEST • ','12V TEST • ')
p.write_text(s)
for n in ['tel.js','t.html']:(P('decoded/assets')/n).write_bytes((w/n).read_bytes())
p=P('work/instalator/installer-test.go')
s=p.read_text().replace('SOKOL OCHRONA CYWILNA 12V-RC1','Sokół Ochrona Cywilna 12V • R3')
p.write_text(s)
# Keep the offline preview visibly distinct from real connectivity.
p=P('make.py')
s=p.read_text().replace('Sokół OC 12V • ','Sokół Ochrona Cywilna 12V • ').replace("s=read(m[1]).replace(","s=read(m[1]).replace('Serwer przyjął zgłoszenie','Symulacja odbioru').replace('Meldunek oczekuje na potwierdzenie','Meldunek • symulacja lokalna').replace(")
p.write_text(s)
p=P('demo.js')
s=p.read_text().replace("if(x.k==='task')","if(x.id)state.ack12=[...(state.ack12||[]),x.id].slice(-100);if(x.k==='task')").replace("else if(x.k==='mark')state.mark.push({...x,lat:x.lat??x.la,lng:x.lng??x.lo})","else if(x.k==='mark')setTimeout(save,0)")
p.write_text(s)
p=P('patch/INSTRUKCJA.txt')
s=p.read_text().replace('SOKÓŁ – Pełna Ochrona Cywilna 12V','Sokół Ochrona Cywilna 12V')
p.write_text(s+'\nR3 • Trasy zaznacza się ręcznie. Szkic telefonu nie jest przesyłany do sztabu.\n')
