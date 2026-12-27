SLIDES={}
B7="file:///home/claude/amdb/b7/"
W7="""<style>
.bgi{position:absolute;left:0;z-index:0;width:1080px}
.h1{font-family:Corm;font-weight:500;letter-spacing:-.015em;line-height:.98;font-variant-numeric:lining-nums}
.ha{font-family:Naskh;font-weight:700;direction:rtl;text-align:right;line-height:1.5}
.a{position:absolute;z-index:3}
.fade{position:absolute;z-index:1;left:0;right:0}
.grain:after{opacity:.025!important}
</style>"""
SLIDES["p1_desk"]=page("dark",W7+f"""<img class="bgi" src="{B7}F_p1.png" style="top:-190px">
<div class="fade" style="top:0;height:260px;background:linear-gradient(180deg,rgba(6,20,40,.82),rgba(6,20,40,0))"></div>
<div class="fade" style="top:900px;bottom:0;background:linear-gradient(180deg,rgba(6,20,40,0),rgba(6,20,40,.9) 28%,#061428 60%)"></div>
"""+header()+"""
<div style="flex:1"></div>
<div class="a h1" style="left:88px;top:952px;font-size:78px">Introduce the person<br>who answers your phone.</div>
<div class="a ha" style="right:88px;top:1136px;font-size:46px;color:#CFE0F0">عرّف مرضاك بمن يردّ على هاتف عيادتك.</div>
"""+FOOTER)

SLIDES["p4_2027"]=page("light",W7+f"""<img class="bgi" src="{B7}F_p4.png" style="top:0">
<div class="fade" style="top:0;height:520px;background:linear-gradient(180deg,rgba(236,241,245,.92),rgba(236,241,245,.55) 60%,rgba(236,241,245,0))"></div>
<div class="fade" style="top:860px;bottom:0;background:linear-gradient(180deg,rgba(236,241,245,0),rgba(236,241,245,.85) 30%,#ECF1F5 70%)"></div>
"""+header()+"""
<div class="a h1" style="left:0;right:0;top:250px;text-align:center;font-size:112px">Happy new year</div>
<div class="a ha" style="left:0;right:0;top:900px;text-align:center;font-size:80px;line-height:1.3;color:#0B2A55">سنة سعيدة</div>
<div class="a" style="left:0;right:0;top:1040px;text-align:center;color:#23405F"><div style="font:500 30px Man">To every doctor, clinic team and lab.</div><div style="font:500 30px/1.7 Plex;direction:rtl">لكل طبيب وفريق عيادة ومخبر.</div></div>
<div style="flex:1"></div>"""+FOOTER)

# ---------- carousel ----------
C7="""<style>
.pr{position:absolute;z-index:3;background:#FBFAF6;padding:16px 16px 16px;box-shadow:0 2px 3px rgba(6,24,46,.18),0 40px 70px rgba(6,24,46,.22)}
.pr img{display:block;width:100%;height:100%;object-fit:cover}
.chip{position:absolute;z-index:4;display:flex;align-items:center;gap:12px;padding:12px 22px;border-radius:999px;font:600 22px Man;white-space:nowrap;box-shadow:0 10px 24px rgba(6,24,46,.18)}
.chip b{font-family:Plex;font-weight:500}
.chip i{width:14px;height:14px;border-radius:50%;display:block}
.sub{position:absolute;z-index:3;font-family:Man;font-weight:500;font-size:28px;line-height:1.45;color:#23405F}
.suba{position:absolute;z-index:3;font-family:Plex;font-weight:500;font-size:28px;line-height:1.6;direction:rtl;text-align:right;color:#23405F}
.vf{position:absolute;inset:16px;pointer-events:none}
</style>"""
def pr(x,y,w,h,r,src,pos="50% 50%",extra=""):
    return f'<div class="pr" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg)"><img src="{B7}{src}" style="object-position:{pos}">{extra}</div>'
def chip(x,y,r,good,e,a):
    bg,col,dot=("#0B2A55","#EEF3F6","#1FB6D3") if good else ("#FBFAF6","#23405F","#9FB0C2")
    return f'<div class="chip" style="left:{x}px;top:{y}px;transform:rotate({r}deg);background:{bg};color:{col}"><i style="background:{dot}"></i>{e}<b>{a}</b></div>'
VF='''<svg class="vf" viewBox="0 0 100 125" preserveAspectRatio="none"><g stroke="#fff" stroke-opacity=".55" stroke-width=".25" fill="none"><path d="M33.3 0V125M66.6 0V125M0 41.6H100M0 83.3H100"/></g></svg>
<svg class="vf" viewBox="0 0 100 125"><g stroke="#fff" stroke-width=".9" fill="none" stroke-linecap="round"><path d="M40 52h-4v4M60 52h4v4M40 73h-4v-4M60 73h4v-4"/></g></svg>'''
SLIDES["p2_carousel_1"]=page("light",W7+C7+header("1 / 5")+"""
<div class="a h1" style="left:88px;top:212px;font-size:90px">Photograph your clinic<br>with your phone.</div>
<div class="a ha" style="right:88px;top:398px;font-size:48px;color:#0B2A55">صوّر عيادتك بهاتفك، بثلاث قواعد.</div>"""
+pr(96,560,390,488,-8,"F_room_lamp.png","45% 50%")+pr(600,575,390,488,7,"F_room_clutter.png","55% 50%")
+pr(300,500,480,600,0,"F_room_ideal.png","50% 50%",VF)
+'<div class="a" style="left:500px;top:1068px;width:80px;height:80px;border-radius:50%;background:#FBFAF6;box-shadow:0 0 0 7px rgba(251,250,246,.6),0 16px 30px rgba(6,24,46,.25)"></div>'
+'<div style="flex:1"></div>'+FOOTER)
def rule(n,title,ar,sub,suba,bad,badpos,badchip):
    return page("light",W7+C7+header(f"{n} / 5")+f"""
<div class="a" style="left:88px;right:88px;top:206px;display:flex;justify-content:space-between;align-items:baseline"><span class="h1" style="font-size:104px">{title}</span><span class="ha" style="font-size:66px;line-height:1.2;color:#0B2A55">{ar}</span></div>
<div class="sub" style="left:88px;width:460px;top:350px">{sub}</div><div class="suba" style="right:88px;width:440px;top:346px">{suba}</div>"""
+pr(92,560,400,500,-5,bad,badpos)+chip(110,1082,-5,False,"Less like this","تجنّب هذا")
+pr(440,520,520,650,3,"F_room_ideal.png")+chip(640,1146,3,True,"More like this","هكذا أفضل")
+'<div style="flex:1"></div>'+FOOTER)
SLIDES["p2_carousel_2"]=rule(2,"Window light","ضوء النافذة","Turn off the lamps and shoot<br>by daylight, window beside you.","أطفئ المصابيح وصوّر في ضوء النهار،<br>والنافذة إلى جانبك.","F_room_lamp.png","50% 50%",0)
SLIDES["p2_carousel_3"]=rule(3,"Chest height","مستوى الصدر","Hold the phone upright at chest<br>height, so the walls stay straight.","أمسك الهاتف مستقيمًا عند صدرك،<br>فتبقى الجدران مستقيمة.","F_room_tilt.png","50% 50%",0)
SLIDES["p2_carousel_4"]=rule(4,"Clear the room","أخلِ المكان","Put boxes, papers and cables<br>away before you take the photo.","أبعِد العلب والأوراق والأسلاك<br>قبل أن تلتقط الصورة.","F_room_clutter.png","50% 50%",0)
SLIDES["p2_carousel_5"]=page("dark",W7+C7+header("5 / 5")+f"""
<div class="a h1" style="left:88px;top:212px;font-size:100px">Before you post.</div>
<div class="a ha" style="right:88px;top:330px;font-size:56px">قبل أن تنشر.</div>
<div class="a" style="left:88px;right:88px;top:500px">
 <div style="display:flex;justify-content:space-between;align-items:center;gap:30px;padding:38px 0;border-top:1.5px solid rgba(201,214,226,.22)"><div style="font:500 34px/1.4 Man">Ask your team before<br>they appear in a photo.</div><div style="font:500 34px/1.6 Plex;direction:rtl;text-align:right">استأذن فريقك قبل<br>أن يظهر في الصورة.</div></div>
 <div style="display:flex;justify-content:space-between;align-items:center;gap:30px;padding:38px 0;border-top:1.5px solid rgba(201,214,226,.22);border-bottom:1.5px solid rgba(201,214,226,.22)"><div style="font:500 34px/1.4 Man">Keep patients<br>out of the frame.</div><div style="font:500 34px/1.6 Plex;direction:rtl;text-align:right">أبقِ المرضى<br>خارج الإطار.</div></div>
</div>
<div class="a" style="left:88px;right:88px;top:1000px;display:flex;justify-content:space-between;align-items:center"><div style="font:500 26px/1.45 Man">We turn your clinic photos<br>into posts, in Arabic and English.</div><div style="display:flex;align-items:center;gap:14px;padding:20px 30px;border-radius:999px;background:#1FB6D3;color:#06182E;font:700 26px Man"><span style="width:30px;height:30px">{ICON["wa"]}</span>+216 93 871 805</div></div>
<div class="a" style="left:88px;right:88px;top:1100px;font:500 26px/1.6 Plex;direction:rtl;text-align:right;color:#C9DCEB">نحوّل صور عيادتك إلى منشورات بالعربية والإنجليزية.</div>
<div style="flex:1"></div>"""+FOOTER)
