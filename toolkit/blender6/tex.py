import sys; sys.path.insert(0,'/home/claude/amdb')
from lux import FONTS
from playwright.sync_api import sync_playwright
def tex(items):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for name,w,h,html in items:
            pg=b.new_page(viewport={'width':w,'height':h})
            f=f'/home/claude/amdb/b6/{name}.html'; open(f,'w').write(f"<meta charset=utf-8><style>{FONTS}*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;overflow:hidden}}</style>{html}")
            pg.goto('file://'+f); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300); pg.screenshot(path=f'/home/claude/amdb/b6/{name}.png'); pg.close()
        b.close()
