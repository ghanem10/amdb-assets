SLIDES = {}

BASE = """<style>
.ln{font-variant-numeric:lining-nums}
.paper{background:#F7F4EE;color:#06182E}
</style>"""

# ---------- P1: new year hours (dark, desk calendar) ----------
P1 = """<style>
.p1h{position:absolute;z-index:3;left:88px;right:88px;top:214px}
.p1h .h1{font-family:Corm;font-weight:500;font-size:86px;line-height:.98;letter-spacing:-.01em}
.p1h .h1 i{font-style:italic;color:#1FB6D3}
.p1h .ar{font-family:Naskh;font-weight:700;font-size:50px;line-height:1.5;direction:rtl;text-align:right;margin-top:18px}
.cal{position:absolute;z-index:2;left:452px;top:690px;width:600px;height:470px;transform:rotate(-4deg);transform-origin:50% 0}
.cal .blk{position:absolute;inset:0;border-radius:10px;background:#EAE4D8;
  box-shadow:0 3px 0 #DCD4C4,0 6px 0 #EAE4D8,0 9px 0 #D6CDBB,0 12px 0 #E6DFD1,0 15px 0 #CFC5B1,
  0 60px 90px rgba(0,0,0,.55),0 18px 30px rgba(0,0,0,.35)}
.cal .pg{position:absolute;inset:0;border-radius:10px;overflow:hidden;background:#F7F4EE;
  clip-path:polygon(0 0,100% 0,100% 74%,78% 100%,0 100%)}
.cal .next{position:absolute;inset:0;border-radius:10px;overflow:hidden;background:#F2EEE6}
.cal .next .nn{position:absolute;right:30px;bottom:18px;font-family:Corm;font-weight:600;font-size:72px;color:#0E7FA0;line-height:1;font-variant-numeric:lining-nums}
.cal .next .nm{position:absolute;right:30px;bottom:96px;font-family:Man;font-weight:600;font-size:17px;color:#6B7F95}
.cal .band{height:104px;background:linear-gradient(180deg,#0E3566,#0B2A55);display:flex;align-items:center;justify-content:space-between;padding:22px 40px 0;color:#EEF3F6}
.cal .band .e{font-family:Man;font-weight:600;font-size:28px;letter-spacing:.02em}
.cal .band .a{font-family:Plex;font-weight:500;font-size:28px;color:#9FB0C2}
.cal .num{text-align:center;font-family:Corm;font-weight:500;font-size:262px;line-height:1;color:#06182E;font-variant-numeric:lining-nums;margin-top:4px;letter-spacing:-.02em}
.cal .day{display:flex;justify-content:center;gap:18px;font-family:Man;font-weight:500;font-size:24px;color:#4A5E76;margin-top:-6px}
.cal .day .a{font-family:Plex}
.cal .curl{position:absolute;right:0;bottom:0;width:22%;height:26%;
  background:linear-gradient(135deg,#FFFFFF 0%,#EDE7DB 45%,#CFC6B4 100%);
  clip-path:polygon(0 100%,100% 0,0 0);transform-origin:0 0;
  filter:drop-shadow(-6px -6px 10px rgba(0,0,0,.25))}
.rings{position:absolute;z-index:3;left:452px;top:662px;width:600px;height:60px;transform:rotate(-4deg);transform-origin:50% 28px}
.ring{position:absolute;top:0;width:18px;height:54px;border-radius:9px;background:linear-gradient(90deg,#5E6F84,#D9E2EA 45%,#8597AB 70%,#4A596B);box-shadow:0 4px 8px rgba(0,0,0,.4)}
.tag{position:absolute;z-index:4;left:318px;top:778px;width:250px;white-space:nowrap;padding:22px 22px 20px 54px;border-radius:12px 6px 6px 12px;background:#F7F4EE;color:#06182E;transform:rotate(8deg);
  box-shadow:0 24px 40px rgba(0,0,0,.45),0 4px 8px rgba(0,0,0,.25)}
.tag:before{content:"";position:absolute;left:20px;top:50%;margin-top:-9px;width:18px;height:18px;border-radius:50%;background:#0B2A55;box-shadow:inset 0 2px 3px rgba(0,0,0,.5)}
.tag .e{font-family:Corm;font-weight:600;font-size:38px;line-height:1}
.tag .a{font-family:Naskh;font-weight:700;font-size:28px;direction:rtl;color:#0E7FA0;margin-top:6px}
.string{position:absolute;z-index:3;left:0;top:0;pointer-events:none}
.where{position:absolute;z-index:3;left:88px;top:926px;width:330px}
.where .k{font-family:Man;font-weight:500;font-size:20px;color:#1FB6D3;margin-bottom:14px;letter-spacing:.02em}
.where .k span{font-family:Plex;color:#9FB0C2;margin-left:10px}
.chip{display:flex;align-items:center;gap:16px;padding:11px 0;border-top:1px solid rgba(201,214,226,.18)}
.chip svg{flex:none;width:34px;height:34px;color:#1FB6D3}
.chip .e{font-family:Man;font-weight:600;font-size:22px}
.chip .a{font-family:Plex;font-weight:400;font-size:20px;color:#9FB0C2;direction:rtl;text-align:left}
</style>"""
I_MAP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/></svg>'
I_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor"/></svg>'
I_WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 20l1.2-3.6A8 8 0 1 1 8 19z"/><path d="M12 8v4l2.5 1.5"/></svg>'
rings = "".join(f'<div class="ring" style="left:{60+i*80}px"></div>' for i in range(7))
SLIDES["p1_hours"] = page("dark", BASE + P1 + header() + f"""
<div class="p1h"><div class="h1">New hours for<br>the new year?<br><i>Tell patients first.</i></div>
<div class="ar">تتغيّر أوقات عملك في رأس السنة؟<br>أخبر مرضاك قبل أن يأتوا.</div></div>
<div class="cal"><div class="blk"></div>
 <div class="next"><div class="nn">1</div></div>
 <div class="pg"><div class="band"><span class="e">December</span><span class="a">ديسمبر</span></div>
  <div class="num">31</div><div class="day"><span>Thursday</span><span class="a">الخميس</span></div></div>
 <svg style="position:absolute;left:0;top:0;overflow:visible" width="600" height="470"><defs><linearGradient id="fl" x1="478" y1="338" x2="539" y2="404" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#EEE8DC"/><stop offset="1" stop-color="#CBC1AE"/></linearGradient>
 <filter id="fs" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="-8" dy="-4" stdDeviation="9" flood-color="#000" flood-opacity=".28"/></filter></defs>
 <path d="M468 470 L600 348 L478 338 Z" fill="url(#fl)" filter="url(#fs)"/></svg>
</div>
<svg class="string" width="1080" height="1350"><path d="M492 690 C 470 738, 440 768, 392 810" stroke="#C9D6E2" stroke-width="2" fill="none" opacity=".8"/></svg>
<div class="rings">{rings}</div>
<div class="tag"><div class="e">New hours</div><div class="a">أوقات جديدة</div></div>
<div class="where"><div class="k">Update them here<span>حدّثها هنا</span></div>
 <div class="chip">{I_MAP}<div><div class="e">Google Maps</div><div class="a">خرائط غوغل</div></div></div>
 <div class="chip">{I_IG}<div><div class="e">Instagram bio</div><div class="a">نبذة إنستغرام</div></div></div>
 <div class="chip">{I_WA}<div><div class="e">WhatsApp away message</div><div class="a">رسالة الغياب على واتساب</div></div></div>
</div>
<div style="flex:1"></div>""" + FOOTER)

# ---------- P4: founded by a doctor (light, prescription pad + pen) ----------
P4 = """<style>
.pad{position:absolute;z-index:2;left:170px;top:206px;width:690px;height:720px;transform:rotate(-2.5deg);border-radius:8px;background:#F7F4EE;color:#06182E;padding:46px 54px 0;
  box-shadow:0 2px 0 #E8E1D3,0 4px 0 #F3EFE7,0 6px 0 #E2DACA,0 8px 0 #F0EBE2,0 50px 80px rgba(11,42,85,.22),0 14px 24px rgba(11,42,85,.14)}
.pad:before{content:"";position:absolute;left:0;right:0;top:0;height:16px;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#0B2A55,#0E3566)}
.lh{display:flex;align-items:center;gap:18px;padding:14px 0 22px;border-bottom:1.5px solid rgba(11,42,85,.14)}
.lh img{width:70px;height:70px;border-radius:50%}
.lh .n{font-family:Man;font-weight:700;font-size:23px}
.lh .t{font-family:Man;font-weight:500;font-size:18px;color:#6B7F95;margin-top:3px}
.lh .ar{margin-left:auto;text-align:right;font-family:Plex;font-weight:500;font-size:19px;color:#6B7F95;direction:rtl;line-height:1.5}
.rx{display:flex;align-items:baseline;justify-content:space-between;margin-top:18px}
.rx .R{font-family:Corm;font-weight:600;font-style:italic;font-size:118px;line-height:1;color:#0E7FA0}
.rx .for{font-family:Corm;font-style:italic;font-size:32px;color:#4A5E76}
.rx .for span{font-family:Plex;font-style:normal;font-size:22px;margin-right:12px;direction:rtl}
.li{display:flex;align-items:baseline;justify-content:space-between;gap:20px;height:78px;padding-top:18px;border-bottom:1px solid rgba(14,127,160,.22)}
.li .e{font-family:Corm;font-weight:500;font-style:italic;font-size:40px;color:#0B2A55;white-space:nowrap}
.li .a{font-family:Plex;font-weight:500;font-size:23px;color:#4A5E76;direction:rtl;white-space:nowrap}
.rf{display:flex;justify-content:space-between;margin-top:30px;font-family:Man;font-weight:600;font-size:19px;color:#0E7FA0;letter-spacing:.01em}.rf .a{font-family:Plex;font-weight:500;direction:rtl;color:#6B7F95}
.pen{position:absolute;z-index:4;left:858px;top:900px;transform:rotate(-78deg);transform-origin:0 0;filter:drop-shadow(0 28px 22px rgba(11,42,85,.35)) drop-shadow(0 6px 6px rgba(11,42,85,.25))}
.p4h{position:absolute;z-index:3;left:88px;right:88px;top:978px}
.p4h .h1{font-family:Corm;font-weight:500;font-size:80px;line-height:1;letter-spacing:-.01em;color:#06182E}
.p4h .h1 i{font-style:italic;color:#0E7FA0}
.p4h .row{display:flex;justify-content:space-between;align-items:flex-end;margin-top:6px}
.p4h .ar{font-family:Naskh;font-weight:700;font-size:48px;line-height:1.45;direction:rtl;text-align:right;color:#0B2A55}
</style>"""
PEN = """<svg width="560" height="60" viewBox="0 0 560 60"><defs>
<linearGradient id="bd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A5A92"/><stop offset=".35" stop-color="#0E3566"/><stop offset="1" stop-color="#051326"/></linearGradient>
<linearGradient id="mt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F7FA"/><stop offset=".45" stop-color="#AEBBC8"/><stop offset="1" stop-color="#5E6F84"/></linearGradient></defs>
<path d="M0 30 L58 20 Q66 19 70 22 L70 38 Q66 41 58 40 Z" fill="url(#mt)"/><path d="M6 30 L60 27" stroke="#4A596B" stroke-width="1.2"/><circle cx="44" cy="30" r="2.2" fill="#4A596B"/>
<rect x="70" y="17" width="34" height="26" rx="3" fill="url(#bd)"/>
<rect x="104" y="14" width="14" height="32" rx="2" fill="url(#mt)"/>
<rect x="118" y="13" width="400" height="34" rx="14" fill="url(#bd)"/>
<rect x="150" y="9" width="250" height="8" rx="4" fill="url(#mt)"/><circle cx="398" cy="13" r="6" fill="url(#mt)"/>
<rect x="300" y="13" width="12" height="34" fill="url(#mt)" opacity=".9"/>
<path d="M518 13 Q556 15 556 30 Q556 45 518 47 Z" fill="url(#bd)"/>
<path d="M130 19 L500 19" stroke="#FFFFFF" stroke-opacity=".28" stroke-width="3" stroke-linecap="round"/></svg>"""
ITEMS = [("Your posts, planned weekly", "منشوراتك، كل أسبوع"),
         ("In Arabic and English", "بالعربية والإنجليزية"),
         ("Written for your patients", "مكتوبة لمرضاك"),
         ("Approved by you first", "بموافقتك قبل النشر")]
items = "".join(f'<div class="li"><span class="e">{e}</span><span class="a">{a}</span></div>' for e, a in ITEMS)
SLIDES["p4_doctor"] = page("light", BASE + P4 + header() + f"""
<div class="pad"><div class="lh"><img src="file:///home/claude/amdb/logo_round.png"><div><div class="n">Aloui Med Digital Bridge</div><div class="t">Dr. Aloui Ghanem, founder</div></div>
<div class="ar">المؤسّس<br>والمدير العام</div></div>
<div class="rx"><span class="R">Rx</span><span class="for"><span>لعيادتك</span>for your practice</span></div>{items}<div class="rf"><span>Refills: every week</span><span class="a">يتجدّد كل أسبوع</span></div></div>
<div class="pen">{PEN}</div>
<div class="p4h"><div class="h1">Founded by a doctor,<br><i>for doctors.</i></div>
<div class="ar" style="margin-top:14px">وكالة أسّسها طبيب، للأطباء والعيادات والمخابر.</div></div>
<div style="flex:1"></div>""" + FOOTER)

# ---------- P2: carousel, anatomy of a treatment post (technical drawing) ----------
P2 = """<style>
.bp{position:absolute;inset:0;z-index:0;background-image:
  linear-gradient(rgba(14,127,160,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(14,127,160,.07) 1px,transparent 1px),
  linear-gradient(rgba(14,127,160,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(14,127,160,.035) 1px,transparent 1px);
  background-size:120px 120px,120px 120px,24px 24px,24px 24px;background-position:-1px -1px}
.dark .bp{background-image:linear-gradient(rgba(31,182,211,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(31,182,211,.07) 1px,transparent 1px);background-size:120px 120px}
.pc{position:absolute;z-index:2;background:#FFFFFF;border-radius:22px;overflow:hidden;color:#06182E;
  box-shadow:0 0 0 1.5px rgba(14,127,160,.35),0 40px 80px rgba(11,42,85,.16)}
.pc .img{height:230px;position:relative;overflow:hidden;background:radial-gradient(90% 120% at 80% 0%,#1C4F86 0%,#0B2A55 55%,#06182E 100%)}
.pc .img svg{position:absolute;inset:0}
.pc .bd{padding:24px 28px 26px}
.pc .tt{display:flex;justify-content:space-between;align-items:baseline}
.pc .tt .e{font-family:Corm;font-weight:600;font-size:36px}
.pc .tt .a{font-family:Naskh;font-weight:700;font-size:26px;direction:rtl;color:#0E7FA0}
.pc .q{margin-top:14px;padding:12px 0;border-top:1px solid rgba(11,42,85,.1)}
.pc .q .e{font-family:Man;font-weight:600;font-size:19px;line-height:1.4}
.pc .q .a{font-family:Plex;font-weight:500;font-size:19px;line-height:1.6;direction:rtl;text-align:right;color:#3A4E66;margin-top:4px}
.steps{display:flex;gap:10px;margin-top:6px}
.steps div{flex:1;border-radius:12px;background:#EEF3F6;padding:10px 8px;text-align:center}
.steps .n{font-family:Corm;font-weight:600;font-size:24px;color:#0E7FA0;line-height:1;font-variant-numeric:lining-nums}
.steps .e{font-family:Man;font-weight:600;font-size:15px;margin-top:4px}
.steps .a{font-family:Plex;font-weight:500;font-size:15px;color:#4A5E76;direction:rtl}
.cta2{display:flex;align-items:center;justify-content:center;gap:10px;margin-top:16px;padding:13px;border-radius:999px;background:#0B2A55;color:#EEF3F6;font-family:Man;font-weight:700;font-size:17px}
.cta2 .a{font-family:Plex;font-weight:500;color:#9FB0C2}
.co{position:absolute;z-index:3;display:flex;align-items:flex-start;gap:16px}
.co .dot{flex:none;width:50px;height:50px;border-radius:50%;background:#0B2A55;color:#EEF3F6;display:flex;align-items:center;justify-content:center;font-family:Corm;font-weight:600;font-size:30px;font-variant-numeric:lining-nums;box-shadow:0 0 0 6px rgba(14,127,160,.14)}
.co .e{font-family:Corm;font-weight:600;font-size:34px;line-height:1.05;color:#06182E}
.co .a{font-family:Naskh;font-weight:700;font-size:25px;line-height:1.5;direction:rtl;text-align:left;color:#0E7FA0;margin-top:4px}
.lead{position:absolute;z-index:2;left:0;top:0;pointer-events:none}
.cv2 .h1{font-family:Corm;font-weight:500;font-size:86px;line-height:.98;letter-spacing:-.01em;color:#06182E}
.cv2 .h1 i{font-style:italic;color:#0E7FA0}
.cv2 .ar{font-family:Naskh;font-weight:700;font-size:50px;line-height:1.5;direction:rtl;text-align:right;color:#0B2A55;margin-top:14px}
.dim{position:absolute;z-index:2;font-family:Man;font-weight:500;font-size:16px;color:#0E7FA0;letter-spacing:.04em}
/* interior */
.iv2 .top{position:absolute;z-index:3;left:88px;right:88px;top:200px}
.iv2 .top .num{font-family:Corm;font-weight:500;font-size:132px;line-height:.8;color:#0E7FA0;font-variant-numeric:lining-nums}
.iv2 .top .e{font-family:Corm;font-weight:500;font-size:70px;line-height:1;margin-top:28px;color:#06182E}
.iv2 .top .a{font-family:Naskh;font-weight:700;font-size:46px;line-height:1.45;direction:rtl;text-align:right;color:#0B2A55;margin-top:10px}
.iv2 .top .p{font-family:Man;font-size:25px;line-height:1.5;color:#3A4E66;margin-top:26px;max-width:880px}
.iv2 .top .pa{font-family:Plex;font-size:25px;line-height:1.7;direction:rtl;text-align:right;color:#3A4E66;margin-top:8px;text-wrap:balance}
.vp{position:absolute;z-index:2;left:88px;right:88px;bottom:150px;height:470px;border-radius:26px;background:#E4EDF3;overflow:hidden;box-shadow:inset 0 0 0 1.5px rgba(14,127,160,.25)}
.vp .lbl{position:absolute;left:28px;top:22px;font-family:Man;font-weight:600;font-size:18px;color:#0E7FA0;display:flex;gap:10px}
.vp .lbl span{font-family:Plex;font-weight:500;color:#6B7F95}
.frag{position:absolute;left:96px;right:70px;background:#fff;border-radius:18px;box-shadow:0 0 0 1.5px rgba(14,127,160,.35),0 30px 60px rgba(11,42,85,.14);padding:26px 34px}
.brk{position:absolute;box-sizing:border-box;width:22px;border:2.5px solid #0E7FA0;border-right:0;border-radius:10px 0 0 10px}
.brk.r{border-right:2.5px solid #0E7FA0;border-left:0;border-radius:0 10px 10px 0}
.tear{position:absolute;left:0;right:0;height:0;border-top:2px dashed rgba(14,127,160,.5)}
</style>"""
IMG = """<svg viewBox="0 0 560 230" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="#1FB6D3" stroke-width="1.5" opacity=".55">
<circle cx="400" cy="70" r="40"/><circle cx="400" cy="70" r="80" opacity=".6"/><circle cx="400" cy="70" r="125" opacity=".35"/><circle cx="400" cy="70" r="175" opacity=".2"/></g>
<path d="M60 180 Q 280 100 520 190" stroke="#EEF3F6" stroke-opacity=".25" stroke-width="1.5" fill="none"/></svg>"""
Q_E = "Thinking about laser hair removal? Here is how a session goes."
Q_A = "تفكّر في إزالة الشعر بالليزر؟ إليك كيف تجري الجلسة."
STEPS = [("1", "Consultation", "استشارة"), ("2", "Session", "جلسة"), ("3", "Follow-up", "متابعة")]
steps_html = '<div class="steps">' + "".join(f'<div><div class="n">{n}</div><div class="e">{e}</div><div class="a">{a}</div></div>' for n, e, a in STEPS) + "</div>"
CTA_HTML = '<div class="cta2">Book a consultation on WhatsApp<span class="a">احجز على واتساب</span></div>'
def postcard(style):
    return (f'<div class="pc" style="{style}"><div class="img">{IMG}</div><div class="bd">'
            f'<div class="tt"><span class="e">Laser hair removal</span><span class="a">إزالة الشعر بالليزر</span></div>'
            f'<div class="q"><div class="e">{Q_E}</div><div class="a">{Q_A}</div></div>{steps_html}{CTA_HTML}</div></div>')

# cover: card 110..610 wide, top 560
LEADS = """<svg class="lead" width="1080" height="1350"><g stroke="#0E7FA0" stroke-width="1.6" fill="none">
<circle cx="586" cy="813" r="5" fill="#0E7FA0"/><path d="M586 813 H 694"/>
<circle cx="586" cy="951" r="5" fill="#0E7FA0"/><path d="M586 951 H 694"/>
<circle cx="586" cy="1068" r="5" fill="#0E7FA0"/><path d="M586 1068 H 694"/>
<path d="M78 520 V 1120" stroke-dasharray="2 6" opacity=".6"/><path d="M70 520 H 86 M70 1120 H 86" />
</g></svg>"""
SLIDES["p2_carousel_1"] = page("light cv2", BASE + P2 + '<div class="bp"></div>' + header("1 / 5") + f"""
<div style="position:absolute;z-index:3;left:88px;right:88px;top:206px"><div class="h1">Three parts of<br>a <i>clear</i> treatment post</div>
<div class="ar">ثلاثة أجزاء لمنشور علاج واضح</div></div>
{postcard("left:110px;top:520px;width:500px").replace('<div class="img">','<div class="img" style="height:150px">')}
{LEADS}
<div class="co" style="left:704px;top:788px"><div class="dot">1</div><div><div class="e">The patient's<br>question</div><div class="a">سؤال المريض</div></div></div>
<div class="co" style="left:704px;top:926px"><div class="dot">2</div><div><div class="e">The session,<br>step by step</div><div class="a">الجلسة خطوة بخطوة</div></div></div>
<div class="co" style="left:704px;top:1043px"><div class="dot">3</div><div><div class="e">One next step</div><div class="a">خطوة واحدة تالية</div></div></div>
<div style="flex:1"></div>""" + FOOTER)

def interior(n, e, a, p, pa, frag, fragtop, bh, pg):
    return page("light iv2", BASE + P2 + '<div class="bp"></div>' + header(pg) + f"""
<div class="top"><div class="num">0{n}</div><div class="e">{e}</div><div class="a">{a}</div><div class="p">{p}</div><div class="pa">{pa}</div></div>
<div class="vp"><div class="lbl">Example<span>مثال</span></div>
<div class="frag" style="top:{fragtop}px">{frag}</div>
<div class="brk" style="left:66px;top:{fragtop}px;height:{bh}px"></div></div>
<div style="flex:1"></div>""" + FOOTER)

F1 = f'<div style="font-family:Man;font-weight:600;font-size:30px;line-height:1.4;color:#06182E">{Q_E}</div><div style="font-family:Plex;font-weight:500;font-size:30px;line-height:1.6;direction:rtl;text-align:right;color:#3A4E66;margin-top:8px">{Q_A}</div>'
F2 = steps_html.replace('class="steps"', 'class="steps" style="gap:16px;margin:0"').replace('<div><div class="n">', '<div style="padding:18px 10px"><div class="n" style="font-size:44px">').replace('class="e">', 'class="e" style="font-size:24px">').replace('class="a">', 'class="a" style="font-size:24px">')
F3 = CTA_HTML.replace('class="cta2"', 'class="cta2" style="margin:0;padding:24px;font-size:26px;gap:18px;white-space:nowrap"')
SLIDES["p2_carousel_2"] = interior(1, "Open with the patient's question", "ابدأ بسؤال المريض",
  "Use the words patients use when they ask you, so they recognise their own question in the first line.",
  "استعمل الكلمات التي يسألك بها المرضى، فيجد المريض سؤاله في السطر الأول.", F1, 153, 192, "2 / 5")
SLIDES["p2_carousel_3"] = interior(2, "Describe the session, step by step", "صِف الجلسة خطوة بخطوة",
  "What happens at the consultation, during the session and after it. Describe the process and leave results to the consultation.",
  "ماذا يحدث في الاستشارة، وخلال الجلسة، وبعدها. صِف الإجراء، واترك الحديث عن النتائج للاستشارة.", F2, 116, 265, "3 / 5")
SLIDES["p2_carousel_4"] = interior(3, "End with one next step", "اختم بخطوة واحدة",
  "One clear action, such as booking a consultation on WhatsApp. One button is easier to follow than three.",
  "إجراء واحد واضح، مثل حجز استشارة على واتساب. زرّ واحد أسهل على المريض من ثلاثة.", F3, 179, 139, "4 / 5")

SLIDES["p2_carousel_5"] = page("dark", BASE + P2 + '<div class="bp"></div>' + header("5 / 5") + f"""
<div style="position:absolute;z-index:3;left:88px;right:88px;top:214px">
<div style="font-family:Corm;font-weight:500;font-size:84px;line-height:1;letter-spacing:-.01em">Want your treatment posts<br>written <i style="color:#1FB6D3">this way?</i></div>
<div style="font-family:Naskh;font-weight:700;font-size:50px;line-height:1.5;direction:rtl;text-align:right;margin-top:16px">نكتب منشورات علاجاتك<br>بالعربية والإنجليزية.</div>
<div style="display:inline-flex;align-items:center;gap:14px;margin-top:34px;padding:22px 34px;border-radius:999px;background:#1FB6D3;color:#06182E;font-family:Man;font-weight:700;font-size:28px">{ICON["wa"].replace('stroke="currentColor"','stroke="#06182E"').replace('<svg ','<svg width="30" height="30" ')}+216 93 871 805</div>
</div>
{postcard("left:590px;top:640px;width:500px;transform-origin:0 0;transform:rotate(4deg) scale(.8);box-shadow:0 0 0 1.5px rgba(31,182,211,.45),0 50px 100px rgba(0,0,0,.5)").replace('<div class="img">','<div class="img" style="height:150px">')}
<div style="position:absolute;z-index:3;left:88px;top:760px;width:420px;font-family:Man;font-size:24px;line-height:1.55;color:#C9D6E2">Save this for the next treatment you post about.<div style="font-family:Plex;direction:rtl;text-align:right;margin-top:12px;color:#9FB0C2">احفظ المنشور لأول علاج تكتب عنه.</div></div>
<div style="flex:1"></div>""" + FOOTER)
