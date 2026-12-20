SLIDES={}
B6="file:///home/claude/amdb/b6/"
W6="""<style>
.bgi{position:absolute;inset:0;z-index:0;width:1080px;height:1350px}
.h1{font-family:Corm;font-weight:500;letter-spacing:-.015em;line-height:.98;font-variant-numeric:lining-nums}
.ha{font-family:Naskh;font-weight:700;direction:rtl;text-align:right;line-height:1.5}
.a{position:absolute;z-index:3}
.fade{position:absolute;z-index:1;left:0;right:0;bottom:0;height:260px}
.grain:after{opacity:.025!important}
</style>"""

SLIDES["p1_search"]=page("light",W6+f"""<img class="bgi" src="{B6}F_p1.png" style="filter:contrast(1.06) brightness(1.02)">
<div class="a" style="z-index:1;inset:0;left:198px;top:742px;right:auto;bottom:auto;width:414px;height:412px;border-radius:50%;backdrop-filter:contrast(1.45) brightness(1.02)"></div><div class="fade" style="height:165px;background:linear-gradient(180deg,rgba(228,236,243,0),rgba(228,236,243,.97) 32%,#E4ECF3)"></div>
"""+header()+"""
<div class="a h1" style="left:88px;top:212px;font-size:92px">Search your name<br>the way a patient does.</div>
<div class="a ha" style="right:88px;top:404px;font-size:50px;color:#0B2A55">ابحث عن اسمك كما يبحث عنك المريض.</div>
<div style="flex:1"></div>"""+FOOTER)

SLIDES["p4_door"]=page("dark",W6+f"""<img class="bgi" src="{B6}F_door.png">
<div class="fade" style="height:230px;background:linear-gradient(180deg,rgba(6,20,40,0),rgba(6,20,40,.88) 60%,rgba(6,20,40,.94))"></div>
"""+header()+"""
<div class="a h1" style="left:88px;top:212px;font-size:88px">Your website is the door<br>that stays open.</div>
<div class="a ha" style="right:88px;top:392px;font-size:48px">موقعك الإلكتروني بابٌ يبقى مفتوحًا.</div>
<div style="flex:1"></div>"""+FOOTER)

# ---------- carousel ----------
C6="""<style>
.lab{position:absolute;z-index:3;display:flex;justify-content:space-between;align-items:baseline}
.lab .e{font-family:Corm;font-weight:600;font-size:66px;line-height:1}
.lab .ar{margin:0;font-family:Naskh;font-weight:700;font-size:44px;direction:rtl;line-height:1}
.tab{position:absolute;z-index:3;text-align:center;font-family:Man;font-weight:600;font-size:22px;display:flex;justify-content:center;gap:12px}
.tab b{font-family:Plex;font-weight:500}
.sub{position:absolute;z-index:3;font-family:Man;font-weight:500;font-size:27px;line-height:1.45;color:#23405F}
.suba{position:absolute;z-index:3;font-family:Plex;font-weight:500;font-size:27px;line-height:1.6;direction:rtl;text-align:right;color:#23405F}
.row{position:absolute;z-index:3;left:146px;color:#06182E}
.row .w{font-family:Man;font-weight:600;font-size:19px;color:#0E7FA0}
.row .e{font-family:Man;font-weight:600;font-size:28px;line-height:1.3;margin-top:3px}
.row .ar{margin:0;font-family:Plex;font-weight:500;font-size:27px;line-height:1.5;direction:rtl;text-align:right;color:#23405F}
.rule{position:absolute;z-index:2;height:1.5px;background:rgba(11,42,85,.14)}
.mc{position:absolute;z-index:3;width:214px;height:132px;display:flex;flex-direction:column;justify-content:center;gap:5px;text-align:center;padding:0 12px}
.mc .e{font-family:Man;font-weight:600;font-size:21px;line-height:1.25}.mc .ar{margin:0;text-align:center;font-family:Plex;font-weight:500;font-size:21px;line-height:1.4;direction:rtl}
.wk{position:absolute;z-index:3;width:214px;text-align:center;font-family:Man;font-weight:600;font-size:19px;color:#B9C8D6;white-space:nowrap}.wk b{font-family:Plex;font-weight:500;margin-left:8px}
</style>"""
def bg(n): return f'<img class="bgi" src="{B6}F_{n}.png">'
def lab(x,y,w,r,col,e,a): return f'<div class="lab" style="left:{x}px;top:{y}px;width:{w}px;color:{col};transform:rotate({r}deg)"><span class="e">{e}</span><span class="ar">{a}</span></div>'
def tab(x,y,r,col,t,a): return f'<div class="tab" style="left:{x}px;top:{y}px;width:270px;color:{col};transform:rotate({r}deg)">{t}<b>{a}</b></div>'
def wk(n): return f"Week {n}"
SLIDES["p2_carousel_1"]=page("light",W6+C6+bg("c1")+header("1 / 5")+"""
<div class="a h1" style="left:88px;top:212px;font-size:92px">Plan January<br>in three folders.</div>
<div class="a ha" style="right:88px;top:404px;font-size:50px;color:#0B2A55">خطّة منشورات يناير في ثلاثة ملفات.</div>"""
+tab(88,579,-.7,"#CFE0F0","January","يناير")+tab(405,757,.5,"#06304A","January","يناير")+tab(722,936,-.3,"#23405F","January","يناير")
+lab(104,646,872,-.7,"#EEF3F6","Answer","أجِب")+lab(104,816,872,.5,"#06182E","Show","أرِهم")+lab(104,1010,872,-.3,"#06182E","Invite","ادعُهم")
+'<div class="a" style="left:104px;right:104px;top:1104px;display:flex;justify-content:space-between;align-items:baseline;color:#23405F"><span style="font-family:Man;font-weight:500;font-size:27px">One post from each folder, every week.</span><span style="font-family:Plex;font-weight:500;font-size:27px;direction:rtl">منشور من كل ملف، كل أسبوع.</span></div>'
+'<div style="flex:1"></div>'+FOOTER)
def inner(n,pg,title,ar,sub,suba,tx,tcol,rows,w,extra=""):
    h="".join(f'<div class="row" style="top:{678+i*120}px;width:{w[i]}px"><div class="w">Week {i+1}</div><div class="e">{e}</div><div class="ar">{a}</div></div>' for i,(e,a) in enumerate(rows))
    h+="".join(f'<div class="rule" style="left:146px;top:{674+i*120}px;width:{w[i]}px"></div>' for i in (1,2,3))
    return page("light",W6+C6+bg(n)+header(pg)+f"""<div class="a" style="left:88px;right:88px;top:212px;display:flex;justify-content:space-between;align-items:baseline"><span class="h1" style="font-size:116px">{title}</span><span class="ha" style="font-size:72px;line-height:1.2;color:#0B2A55">{ar}</span></div>
<div class="sub" style="left:88px;width:440px;top:376px">{sub}</div><div class="suba" style="right:88px;width:430px;top:372px">{suba}</div>{tab(tx,579,0,tcol,"January","يناير")}{h}{extra}<div style="flex:1"></div>"""+FOOTER)
SLIDES["p2_carousel_2"]=inner("c2","2 / 5","Answer","أجِب","One question patients ask you,<br>answered in plain words.","سؤال واحد يطرحه عليك مرضاك،<br>وجوابه بكلمات بسيطة.",118,"#CFE0F0",
 [("Does laser hair removal hurt?","هل تؤلم إزالة الشعر بالليزر؟"),("How do I prepare for a peel?","كيف أستعدّ لجلسة التقشير؟"),("How is the number of sessions decided?","كيف يُحدَّد عدد الجلسات؟"),("When can I wear makeup again?","متى أستطيع وضع المكياج؟")],[740]*4)
def ph(x,y,d,src,pos,size): return f'<div style="position:absolute;z-index:3;left:{x}px;top:{y}px;width:262px;height:250px;transform:rotate({d}deg)"><div style="position:absolute;left:13px;top:13px;width:236px;height:206px;background:url({B6}{src}) {pos}/{size} no-repeat"></div></div>'
SLIDES["p2_carousel_3"]=inner("c3","3 / 5","Show","أرِهم","One look inside the clinic,<br>taken with your phone.","نظرة واحدة داخل العيادة،<br>تصوّرها بهاتفك.",405,"#06304A",
 [("The entrance and waiting room","المدخل وقاعة الانتظار"),("How a consultation goes","كيف تجري الاستشارة"),("Who answers the phone","من يردّ على الهاتف"),("A room being prepared","تجهيز غرفة العلاج")],[500,500,500,500],
 ph(706,640,5,"F_lit.png","50% 60%","380px")+ph(738,900,-4,"F_door.png","68% 62%","400px"))
SLIDES["p2_carousel_4"]=inner("c4","4 / 5","Invite","ادعُهم","One practical detail that makes<br>the next step easy.","معلومة عملية واحدة<br>تسهّل الخطوة التالية.",692,"#23405F",
 [("Opening hours for the new year","أوقات العمل في السنة الجديدة"),("How to book on WhatsApp","كيف تحجز عبر واتساب"),("How to find the clinic","كيف تصل إلى العيادة"),("What to bring to a first visit","ماذا تُحضر في الزيارة الأولى")],[740,480,480,480],
 '<div style="position:absolute;z-index:3;left:668px;top:905px;width:330px;height:206px;transform:rotate(-5deg);padding:34px 20px 0 118px;color:#06182E"><div style="font:600 38px Corm;line-height:1">First visit</div><div style="font:700 28px Naskh;direction:rtl;text-align:left;line-height:1.5;color:#0B2A55">الزيارة الأولى</div><div style="height:1.5px;background:rgba(11,42,85,.2);margin:22px 0 0 -84px"></div><div style="height:1.5px;background:rgba(11,42,85,.2);margin:24px 0 0 -84px"></div></div>')
G=[[("Does it hurt?","هل تؤلم؟"),("How do I prepare?","كيف أستعدّ؟"),("How many sessions?","كم جلسة؟"),("Makeup again?","متى المكياج؟")],
   [("Waiting room","قاعة الانتظار"),("Consultation","الاستشارة"),("The front desk","الاستقبال"),("Treatment room","غرفة العلاج")],
   [("Opening hours","أوقات العمل"),("How to book","كيف تحجز"),("Find the clinic","موقع العيادة"),("First visit","الزيارة الأولى")]]
g="".join(f'<div class="wk" style="left:{88+k*230}px;top:540px">Week {k+1}<b>الأسبوع <span style="font-family:Man">{k+1}</span></b></div>' for k in range(4))
for r in range(3):
    for k in range(4):
        rot=(-.9,.6,-.4,.8)[(k+r)%4]; col=("#EEF3F6","#04233A","#06182E")[r]
        g+=f'<div class="mc" style="left:{88+k*230}px;top:{586+r*146}px;transform:rotate({rot}deg);color:{col}"><div class="e">{G[r][k][0]}</div><div class="ar">{G[r][k][1]}</div></div>'
SLIDES["p2_carousel_5"]=page("dark",W6+C6+bg("c5")+header("5 / 5")+"""
<div class="a h1" style="left:88px;top:212px;font-size:92px">Four weeks,<br>twelve posts.</div>
<div class="a ha" style="right:88px;top:404px;font-size:50px">أربعة أسابيع، اثنا عشر منشورًا.</div>"""+g+f"""
<div class="a" style="left:88px;right:88px;top:1068px;display:flex;justify-content:space-between;align-items:center"><div style="font-family:Man;font-weight:500;font-size:26px;line-height:1.45">We plan, write and design<br>your month with you.</div><div style="display:flex;align-items:center;gap:14px;padding:20px 30px;border-radius:999px;background:#1FB6D3;color:#06182E;font:700 26px Man"><span style="width:30px;height:30px">{ICON["wa"]}</span>+216 93 871 805</div><div style="font-family:Plex;font-weight:500;font-size:26px;line-height:1.6;direction:rtl;text-align:right">نخطّط شهرك ونكتبه<br>ونصمّمه معك.</div></div>
<div style="flex:1"></div>"""+FOOTER)
