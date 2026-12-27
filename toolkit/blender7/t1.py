import sys; sys.path.insert(0,'.'); from tex import tex
tex([("badge",1200,1800,"""<style>body{background:#FBFAF6;color:#06182E;font-family:Man,Plex;position:relative}
.slot{position:absolute;left:470px;top:70px;width:260px;height:52px;border-radius:26px;background:#2A3B52;box-shadow:inset 0 6px 10px rgba(0,0,0,.5)}
.band{position:absolute;left:0;right:0;top:180px;height:16px;background:#1FB6D3}
.k{position:absolute;left:110px;top:300px;font-weight:600;font-size:64px;color:#0E7FA0}
.ka{position:absolute;right:110px;top:282px;font-family:Plex;font-weight:500;font-size:66px;color:#0E7FA0;direction:rtl}
.h{position:absolute;left:110px;top:640px;font-family:Corm;font-weight:500;font-size:150px;line-height:1}
.ha{position:absolute;right:110px;top:1080px;font-family:Naskh;font-weight:700;font-size:118px;direction:rtl;line-height:1}
.l{position:absolute;left:110px;right:110px;height:5px;background:#0B2A55;opacity:.8}
.f{position:absolute;left:110px;right:110px;bottom:120px;display:flex;justify-content:space-between;font-size:46px;color:#6B7F95;font-weight:500}
.f b{font-family:Plex;font-weight:500}
</style><div class=slot></div><div class=band></div><div class=k>Front desk</div><div class=ka>الاستقبال</div>
<div class=h>Hello, I'm</div><div class=l style="top:960px"></div><div class=ha>مرحبًا، أنا</div><div class=l style="top:1400px"></div>
<div class=f><span>Ask me about booking</span><b>اسألني عن الحجز</b></div>""")])
