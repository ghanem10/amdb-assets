from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file:///home/claude/amdb/reel6/_built.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(800)
    pg.evaluate("""()=>{setTime(0);document.getElementById('h0').style.display='none';document.getElementById('cap').style.display='none';document.getElementById('top').style.top='262px';
    const d=document.createElement('div');d.className='abs';d.style.cssText='left:60px;right:60px;top:1318px;text-align:center';d.innerHTML='<div style="font:700 66px/1.4 Naskh;direction:rtl">العاشرة والنصف، والكرسي فارغ.</div><div style="font:500 70px/1.1 Corm;font-variant-numeric:lining-nums;margin-top:10px">10:30, and the chair is empty.</div>';document.body.appendChild(d)}""")
    pg.screenshot(path='cover.jpg',type='jpeg',quality=93); b.close()
