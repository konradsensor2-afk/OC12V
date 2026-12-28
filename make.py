from pathlib import Path
import base64,re
root=Path('work/serwer/web')
def read(f):return (root/f).read_text()
def uri(f,t):return 'data:'+t+';base64,'+base64.b64encode((root/f).read_bytes()).decode()
app=read('app.js')
seed=app.split("const mine=D.people;Object.assign(D,",1)[1].split(');open=!isM()',1)[0]
for mode,page in [('Windows','index.html'),('Telefon','t.html')]:
 html=read(page).replace('ikona.ico',uri('ikona.ico','image/x-icon'))
 css=read('fonts.css')+read('leaflet.css')
 css=re.sub(r'url\(([^)]+\.woff2)\)',lambda m:'url('+uri(m[1],'font/woff2')+')',css)
 html=re.sub('<link[^>]+(?:fonts|leaflet).css[^>]*>','',html)
 html=html.replace('<head>','''<head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; font-src data:; img-src data: blob:; media-src data: blob:; connect-src 'none'; form-action 'none'"><style>'''+css+'''</style>''')
 demo=read('polska.json')
 js=Path('demo.js').read_text().replace('MODE',repr(mode)).replace('SEED',seed)
 html=html.replace('<body>','''<body><div style="background:#ffd269;color:#162636;display:flex;align-items:center;justify-content:center;gap:12px;font:bold 12px system-ui;height:32px;position:fixed;top:0;left:0;right:0;z-index:999999">12V • ĆWICZENIA OFFLINE <button id="reset12" style="border:none;background:#182e46;color:white;font:600 12px system-ui;padding:3px 9px;border-radius:5px;min-height:0;width:auto">Reset</button></div><script>'''+js+'''</script>''')
 def embed(m):
  s=read(m[1]).replace("fetch('polska.json')","Promise.resolve({json:()=>("+demo+")})").replace('const N=window.OC?App():Web();','const N=window.sim12;').replace("Połączono ze sztabem.","Symulacja • bez połączenia.").replace('Sztab dostał.','Symulacja.').replace("?'Online'","?'Demo'").replace('Przytrzymaj 2 sekundy','Tylko symulacja').replace("navigator.geolocation","undefined")
  return '<script>'+s.replace('</script','<\\/script')+'</script>'
 html=re.sub('<script src="([^"]+)"></script>',embed,html)
 html=html.replace('<body>', '<body style="margin:0">')
 import json
 wrapper='''<!doctype html><html lang="pl"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Sokół OC 12V • '''+mode+'''</title><style>body{margin:0;background:#0d2038}iframe{display:block;width:100%;height:100dvh;border:0;margin:auto}</style><iframe title="Sokół OC 12V"></iframe><script>document.querySelector("iframe").srcdoc='''+json.dumps(html,ensure_ascii=False).replace('</','<\\/')+'''</script></html>'''
 # Reserve space above the app without moving its fixed controls.
 a=html.index('<div style="background:#ffd269');b=html.index('</div>',a)+6
 bar=html[a:b]
 html=html[:a]+html[b:]
 html=html.replace("document.getElementById('reset12')","parent.document.getElementById('reset12')")
 wrapper=wrapper.split('<iframe title')[0].replace('100dvh','calc(100dvh - 32px)')+'<body style="padding-top:32px">'+bar+'<iframe title="Sokół OC 12V" style="'+('max-width:510px' if mode=='Telefon' else '')+'"></iframe><script>document.querySelector("iframe").srcdoc='+json.dumps(html,ensure_ascii=False).replace('</','<\\/')+'</script></body></html>'
 Path('Sokol-OC-12V-'+mode+'.html').write_text(wrapper)
