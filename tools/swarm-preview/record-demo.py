from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,os
r=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE'),headless=True,args=['--no-sandbox','--allow-file-access-from-files'])
 page=b.new_page(viewport={'width':1440,'height':810},device_scale_factor=1)
 page.goto((r/'demo-replay/Swarm-Preview.html').as_uri());page.wait_for_function("document.querySelector('video').readyState>=2")
 out=r/'Swarm-Preview-V2-Demo.mp4'
 proc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','15','-vcodec','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','fast','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
 for i in range(120):
  page.evaluate("(t)=>{document.querySelector('video').currentTime=t}",2+i/15)
  page.wait_for_function("!document.querySelector('video').seeking")
  page.evaluate("()=>new Promise(requestAnimationFrame)")
  proc.stdin.write(page.screenshot(type='jpeg',quality=86))
 proc.stdin.close();assert proc.wait()==0
 b.close()
