from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for m,w in [('Telefon',390),('Windows',1400)]:
  p=b.new_page(viewport=dict(width=w,height=850))
  p.on('pageerror',lambda e: print(str(e)[:120],e.stack[:175]))
  p.goto(Path('Sokol-OC-12V-'+m+'.html').resolve().as_uri())
  p.wait_for_timeout(650)
  f=p.frames[-1];print(m,f.locator('body').inner_text()[:380])
  print(f.locator('button:visible').all_text_contents()[:10])
  try:
   if m=='Telefon':
    for t in ['mapa','punkty','czat','menu','start']:f.locator('nav [data-i='+t+']').click(timeout=1500)
   else:f.get_by_text('Dyżury i zastępstwa',exact=True).first.click(timeout=2000)
   print('AFTER',f.locator('body').inner_text()[-360:])
  except Exception as e:print('FAILED',str(e)[:280])
  p.close()
