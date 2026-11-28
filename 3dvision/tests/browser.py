from pathlib import Path
from playwright.sync_api import sync_playwright
import threading,http.server,functools
root=Path(__file__).resolve().parents[1]
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=10000)
 page=b.new_page(viewport={'width':1440,'height':1000}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 url=f'http://127.0.0.1:{server.server_port}/index.html';page.goto(url,wait_until='domcontentloaded');page.locator('#main h1').wait_for(timeout=5000)
 for route in ['week-1','week-5','week-8','lesson-21','lesson-18','opencv','cv-stereo','cv-pnp','labs','projects','progress']:
  page.evaluate('(h)=>location.hash=h',route);page.wait_for_timeout(150);assert page.locator('#main h1').count()>0,route
  if route.startswith('lesson-'):
   s=page.locator('[data-index]');s.fill('5');assert page.locator('[data-result]').inner_text();page.locator('#master').check();page.reload();assert page.locator('#master').is_checked()
  if route=='opencv':page.locator('#api-filter').fill('solvePnP');assert page.locator('.api-entry').count()==2
  if route.startswith('cv-'):assert page.locator('.output-grid img').count()>0
 assert not errors,errors
 print('Browser routes, sliders, progress persistence and API search passed')
 b.close()
