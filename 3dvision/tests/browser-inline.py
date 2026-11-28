"""Browser DOM smoke test. Inlines local scripts because the sandbox blocks localhost.
This does not test HTTP hosting, external links, or browser persistence across reloads.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]
html=BeautifulSoup((root/'index.html').read_text(),'html.parser')
for tag in html.find_all('script'):
 if tag.get('src'):
  tag.string=(root/tag['src']).read_text().replace('</script','<\\/script');del tag['src']
for tag in html.find_all('link',rel='stylesheet'):
 new=html.new_tag('style');new.string=(root/tag['href']).read_text();tag.replace_with(new)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(str(html),wait_until='domcontentloaded',timeout=15000);assert page.locator('#main h1').count()==1
 for route in [f'week-{i}' for i in range(1,13)]+[f'lesson-{i}' for i in range(1,61)]+['opencv','cv-stereo','cv-pnp','labs','projects','progress','interviews','resources','notation']:
  page.evaluate('(h)=>{location.hash=h;render()}',route);page.wait_for_timeout(30);assert page.locator('#main h1').count()==1,route
  if route.startswith('lesson-'):
   s=page.locator('[data-concept] [data-index]');s.fill('5');assert page.locator('[data-concept] [data-result]').inner_text();page.locator('#master').check();assert page.evaluate('state.done[state.last]')
  if route=='opencv':page.locator('#api-filter').fill('solvePnP');assert page.locator('.api-entry').count()==2
  if route.startswith('cv-'):assert page.locator('.output-grid img').count()>0
  print('PASS',route)
 assert not errors,errors
 page.evaluate("location.hash='lesson-21';render()");page.wait_for_timeout(100);page.screenshot(path=str(root/'tests'/'desktop-preview.png'))
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(100);page.screenshot(path=str(root/'tests'/'mobile-preview.png'));print('Mobile viewport width:',page.evaluate('document.documentElement.scrollWidth'))
 b.close();print('PASS: inlined browser route/controls/state smoke test; persistent storage and network hosting not tested')
