from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file:///home/claude/amdb/reel7/_built.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(800)
    pg.evaluate("""()=>{setTime(13.4);document.getElementById('h3').style.display='none';document.getElementById('cap').style.display='none';
    const d=document.createElement('div');d.className='abs';d.style.cssText='left:60px;right:60px;top:205px;text-align:center;z-index:9';d.innerHTML='<div style="font:500 92px/1 Corm">Pin three posts.</div><div style="font:700 66px/1.5 Naskh;direction:rtl;margin-top:6px">ثبّت ثلاثة منشورات.</div>';document.body.appendChild(d)}""")
    pg.screenshot(path='/home/claude/amdb/reel7/p3_reel_cover.jpg',type='jpeg',quality=93); b.close()
