import sys,time,shutil,tempfile,secrets,subprocess,httpx
from pathlib import Path
from playwright.sync_api import sync_playwright
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)/'pc';shutil.copytree('pc',root)
 runtime=root/'.nova/web/runtime/bin';runtime.mkdir(parents=True);(runtime/'python').symlink_to(sys.executable)
 proc=subprocess.Popen([sys.executable,'nova_server.py','--no-browser'],cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--no-sandbox'])
   page=browser.new_page();page.set_default_timeout(8000)
   page.on('pageerror',lambda err:print(err));page.on('dialog',lambda d:d.accept())
   url='http://127.0.0.1:8765';web='http://127.0.0.1:8787'
   time.sleep(1);page.goto(url);page.click('[data-page=web]')
   secret=secrets.token_urlsafe(18)
   page.fill('#ownerPassword',secret);page.fill('#ownerAgain',secret);page.click('#ownerSubmit')
   page.click('#preview')
   page.wait_for_selector('#webLink a',timeout=15000)
   b=browser.new_page();b.set_default_timeout(6000);b.on('pageerror',lambda err:print(err))
   b.goto(web);b.wait_for_selector('#switch');b.set_viewport_size({'width':375,'height':780})
   assert b.evaluate('document.documentElement.scrollWidth<=375')
   b.click('#switch');b.fill('#user','member1');b.fill('#pass',secrets.token_urlsafe(16));b.click('#submit');b.wait_for_selector('#autoNext')
   b.uncheck('#autoNext');b.wait_for_function("!document.getElementById('autoNext').disabled")
   assert b.request.get(web+'/admin/web').status==404
   assert b.request.post(web+'/admin/web',data={'action':'createOwner'},headers={'X-Nova-Web':'1','Origin':web}).status==404
   assert page.evaluate("async()=> (await api('/admin/web')).users[0].autoplay")==0
   page.click('[data-op=approve]');page.wait_for_selector('[data-op=restrict]')
   b.reload();b.wait_for_selector('#autoNext');assert not b.is_checked('#autoNext')
   page.click('[data-op=revoke]');page.wait_for_selector('[data-op=revoke]',state='detached')
   assert b.request.get(web+'/library').status==401
   page.click('#lockOwner');page.wait_for_selector('#ownerPassword')
   assert 'users' not in page.evaluate("async()=>await api('/admin/web')")
   page.fill('#ownerPassword',secret);page.click('#ownerSubmit');page.click('#stopWeb')
   print('PASS desktop owner setup, mobile signup, public isolation, preferences, approval, revoke, lock and login')
   browser.close()
 finally:proc.terminate();proc.wait()
