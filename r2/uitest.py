from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 for m,w in [('Windows',1440),('Telefon',390)]:
  p=b.new_page(viewport=dict(width=w,height=900));p.set_default_timeout(4000)
  p.on('pageerror',lambda e: print('JS error',str(e)[:140],e.stack[:120]))
  p.goto(Path('Sokol-OC-12V-'+m+'.html').resolve().as_uri())
  p.wait_for_timeout(900)
  f=p.frames[-1]
  try:
   if m=='Telefon':
    for _ in range(4):
     q=f.locator('[data-a=powzam]')
     if not q.count():break
     q.first.click()
    f.locator('nav [data-i=mapa]').click()
    f.locator('[data-pen=kit]').click()
    f.locator('[data-pen=line]').click()
    p.mouse.click(125,485);p.mouse.click(246,533)
    print('Mobile',f.locator('#sketch12').inner_text())
    f.locator('[data-pen=undo]').click()
    f.locator('[data-pen=redo]').click()
   else:
    f.locator('#fold12').click()
    assert not f.locator('#side').is_visible()
    f.locator('#fold12').click()
    assert f.locator('#side').is_visible()
    assert f.locator('#side').bounding_box()['y']>=f.locator('#fold12').bounding_box()['y']+f.locator('#fold12').bounding_box()['height']
    print('Icons',f.locator('#nav svg path').evaluate_all("els=>els.slice(0,8).map(e=>e.getAttribute('d').length)"))
    f.locator('#tools [data-a=drawr]').click()
    p.mouse.click(440,470);p.mouse.click(604,540)
    print('Desktop',f.locator('#hint').inner_text())
    f.locator('#hint [data-a=back1]').click()
    f.locator('#hint [data-a=redo12]').click()
    f.locator('#hint [data-a=endr]').wait_for()
   print('UI PASS',m)
  finally:p.screenshot(path=m+'.png')
  p.close()
