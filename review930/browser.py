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
   time.sleep(1);page.goto(url+'/#owner');assert not page.is_visible('#queueAll')
   secret=secrets.token_urlsafe(18)
   page.fill('#ownerPassword',secret);page.fill('#ownerAgain',secret);page.click('#ownerSubmit')
   page.wait_for_selector('#nav [data-page=setup].active');page.click('[data-page=web]');page.wait_for_selector('#preview')
   (root/'Web Library'/'Sample.mp4').write_bytes(b'test')
   page.wait_for_selector('#lobbyUse')
   page.fill('#inviteField','https://sample.chess-test.ts.net:8443/#chess='+'a'*48)
   page.click('#lobbyUse')
   page.locator('#lobbyState').filter(has_text='sample.chess-test.ts.net').wait_for()
   page.click('#lobbyLocal')
   page.locator('#lobbyState').filter(has_text='Local lobby').wait_for()
   page.click('#preview')
   page.wait_for_selector('#webLink a',timeout=15000)
   b=browser.new_page();b.set_default_timeout(6000);b.on('pageerror',lambda err:print(err))
   b.goto(web);b.wait_for_selector('#switch');b.set_viewport_size({'width':375,'height':780})
   assert b.evaluate('document.documentElement.scrollWidth<=375')
   b.click('#switch');b.fill('#user','member1');b.fill('#pass',secrets.token_urlsafe(16));b.click('#submit');b.wait_for_selector('#autoNext')
   b.uncheck('#autoNext');b.wait_for_selector('#autoNext:enabled')
   assert b.request.get(web+'/admin/web').status==404
   assert b.request.post(web+'/admin/web',data={'action':'createOwner'},headers={'X-Nova-Web':'1','Origin':web}).status==404
   assert b.locator('[data-id=owner],[data-id=web]').count()==0
   assert b.request.post(web+'/admin/owner',data={'action':'cancel'},headers={'X-Nova-Web':'1','Origin':web}).status==404
   assert b.request.get(web+'/admin/state').status==404
   page.click('[data-op=approve]');page.wait_for_selector('[data-op=restrict]')
   b.reload();b.wait_for_selector('#autoNext');assert not b.is_checked('#autoNext')
   assert b.locator('#windows').get_attribute('href').endswith('/windows')
   b.click('#hideRoku') if b.is_visible('#hideRoku') else None
   assert b.evaluate('document.documentElement.scrollWidth<=375')
   b.set_viewport_size({'width':1280,'height':850})
   b.on('dialog',lambda d:d.accept('Watch'))
   b.click('[data-id=playlists]');b.click('#addList');b.wait_for_selector('#removeList')
   b.click('[data-id=video]');b.get_by_text('Add to playlist',exact=True).click();b.select_option('#cards select','Watch')
   b.wait_for_selector('#cards select',state='detached')
   b.click('[data-id=playlists]');b.wait_for_selector('#cards article')
   b.get_by_text('Archive',exact=True).click();b.wait_for_selector('#cards article',state='detached')
   b.click('[data-id=archive]');b.get_by_text('Restore',exact=True).click();b.wait_for_selector('#cards article',state='detached')
   b.click('[data-id=studio]');b.get_by_text('Lagoon',exact=True).click();b.wait_for_selector('body[data-look=lagoon]')
   b.click('[data-id=devices]');assert b.get_attribute('#tools a','href')==url+'/#devices'
   desktop=browser.new_page();desktop.goto(url+'/#owner');desktop.wait_for_selector('#ownerPassword',timeout=6000)
   assert not desktop.is_visible('#queueAll') and not desktop.is_visible('#nav')
   assert b.locator('[data-id=owner],[data-id=web]').count()==0
   desktop.fill('#ownerPassword',secrets.token_urlsafe(16));desktop.click('#ownerSubmit');desktop.wait_for_selector('#ownerError:not(:empty)',timeout=6000)
   assert not desktop.is_visible('#nav')
   win=browser.new_page();win.goto(web+'/windows')
   assert win.locator('#setupExe').get_attribute('href').endswith('/9.30.1/NovaHub-Setup-9.30.1.exe')
   assert win.evaluate("document.querySelector('img').naturalWidth")==256
   b.click('[data-id=games]');b.wait_for_selector('#boardGrid button')
   b.locator('#boardGrid button').nth(52).click()
   b.wait_for_timeout(400)
   b.locator('#boardGrid button').nth(36).click()
   b.get_by_text('Black to move').wait_for()
   b.get_by_text('Four in a Row',exact=True).click()
   b.get_by_text('Coral to drop').wait_for()
   b.locator('#boardGrid button').first.click();b.get_by_text('Blue to drop').wait_for()
   b.get_by_text('Card Pairs',exact=True).click();b.get_by_text('Player 1',exact=True).wait_for()
   assert b.locator('#boardGrid button').count()==16
   print('PASS download page and three browser games')
   b.click('[data-id=creator]');b.fill('#packName','Sample');b.fill('#packBody','Sample text')
   with b.expect_download() as download:b.click('#tools button')
   assert download.value.suggested_filename=='Nova_Page.novaapp'
   print('PASS mobile layout, playlists, archive, theme, desktop routing, pack download')
   page.click('[data-op=revoke]');page.wait_for_selector('[data-op=revoke]',state='detached')
   assert b.request.get(web+'/library').status==401
   page.click('#lockOwner');page.wait_for_selector('#ownerPassword')
   assert not page.is_visible('#nav')
   page.fill('#ownerPassword',secret);page.click('#ownerSubmit');page.click('[data-page=owner]');page.wait_for_selector('#queueAll');page.click('[data-page=web]');page.click('#stopWeb')
   print('PASS desktop owner setup, mobile signup, public isolation, preferences, approval, revoke, lock and login')
   browser.close()
 finally:proc.terminate();proc.wait()
