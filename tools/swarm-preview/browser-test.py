import pathlib,os
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE'),headless=True,args=['--no-sandbox','--allow-file-access-from-files','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':1600,'height':900},device_scale_factor=1)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((root/'demo-replay/Swarm-Preview.html').as_uri())
 page.wait_for_function("Number.isFinite(document.querySelector('video').duration)")
 page.wait_for_function("document.querySelector('video').readyState>=2")
 page.locator('.sceneBtn').nth(1).click()
 page.wait_for_function("document.querySelector('#activeScene').textContent.includes('Structure')")
 page.evaluate("document.querySelector('video').currentTime=4.2")
 page.wait_for_function("!document.querySelector('video').seeking")
 page.screenshot(path=str(root/'qa.png'))
 assert page.locator('.sceneClip').count()==4
 assert page.locator('.waveform path').count()==1
 assert '4 scenes' in page.locator('#trackMeta').inner_text()
 page.locator('#count').select_option('32');assert page.locator('.cursor').count()==32
 page.locator('#count').select_option('8')
 page.locator('#play').click();page.wait_for_function("document.querySelector('video').currentTime>4.4")
 page.locator('#play').click();assert page.evaluate("document.querySelector('video').paused")
 page.locator('#next').click();page.wait_for_function("document.querySelector('#activeScene').textContent.includes('Rhythm')")
 page.locator('#capture').click();assert page.locator('body').evaluate("(e)=>e.classList.contains('capture')")
 assert page.locator('.replay').is_visible()
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not errors,errors
 print('PASS: Chromium seeks, scene synchronization, 32 cursors, waveform, play/pause, capture and narrow viewport')
 b.close()
