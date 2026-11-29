SLIDES = {}

BASE = """<style>
.ui{font-family:Man}
.uiar{font-family:Plex;direction:rtl}
.ln{font-variant-numeric:lining-nums}
</style>"""

# ---------- P1: the day after (light, typography as image) ----------
P1 = """<style>
.p1d{position:absolute;z-index:3;left:88px;top:236px;display:flex;align-items:center;gap:16px;font-family:Man;font-weight:500;font-size:24px;color:#0E7FA0}
.p1d .a{font-family:Plex;color:#6B7F95;direction:rtl}
.p1d .bar{width:44px;height:1.5px;background:#0E7FA0}
.clock{position:absolute;z-index:1;left:66px;top:262px;font-family:Corm;font-weight:500;font-size:390px;line-height:1;letter-spacing:-.03em;color:#0B2A55;font-variant-numeric:lining-nums}
.clock span{color:#0E7FA0;opacity:.55}
.noti{position:absolute;z-index:3;left:150px;right:70px;top:540px;border-radius:38px;padding:26px 32px 28px;
  background:rgba(255,255,255,.82);backdrop-filter:blur(14px);
  box-shadow:0 40px 80px rgba(11,42,85,.18),0 2px 0 rgba(255,255,255,.9) inset,0 0 0 1px rgba(11,42,85,.06)}
.noti .top{display:flex;align-items:center;gap:16px}
.noti .ic{width:56px;height:56px;border-radius:15px;background:linear-gradient(140deg,#1FB6D3,#0E7FA0);display:flex;align-items:center;justify-content:center}
.noti .who{font-family:Man;font-weight:700;font-size:25px;color:#06182E}
.noti .now{margin-left:auto;font-family:Man;font-size:20px;color:#6B7F95}
.noti .m{font-family:Plex;font-weight:500;font-size:28px;line-height:1.6;direction:rtl;text-align:right;color:#06182E;margin-top:16px;text-wrap:balance}
.noti .me{font-family:Man;font-size:21px;line-height:1.5;color:#4A5E76;margin-top:10px}
.p1h{position:absolute;z-index:3;left:88px;right:88px;top:872px}
.p1h .h1{font-family:Corm;font-weight:500;font-size:80px;line-height:1;letter-spacing:-.01em;color:#06182E}
.p1h .h1 i{font-style:italic;color:#0E7FA0}
.p1h .ar{font-family:Naskh;font-weight:700;font-size:48px;line-height:1.45;direction:rtl;text-align:right;color:#0B2A55;margin-top:14px}
</style>"""
CHAT = '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.9"><path d="M4 20l1.2-3.6A8 8 0 1 1 8 19z"/></svg>'
SLIDES["p1_dayafter"] = page("light", BASE + P1 + header() + f"""
<div class="p1d"><span>The day after the visit</span><span class="bar"></span><span class="a">اليوم التالي للزيارة</span></div>
<div class="clock">10<span>:</span>00</div>
<div class="noti"><div class="top"><div class="ic">{CHAT}</div><div class="who">Your clinic</div><div class="now">now</div></div>
<div class="m">صباح الخير، كيف حالك بعد زيارة الأمس؟ إن كان لديك سؤال عن تعليمات الطبيب، ردّ على هذه الرسالة.</div>
<div class="me">Good morning. How are you after yesterday's visit? If you have a question about the doctor's instructions, reply here.</div></div>
<div class="p1h"><div class="h1">One message,<br><i>the day after.</i></div>
<div class="ar">رسالة واحدة في اليوم التالي<br>تقول للمريض: لم ننسَك.</div></div>
<div style="flex:1"></div>""" + FOOTER)

# ---------- P4: labs, pinned card (dark, bottom-heavy) ----------
P4 = """<style>
.card{position:absolute;z-index:2;left:150px;top:228px;width:1000px;height:500px;border-radius:30px;background:#F6F9FB;color:#06182E;
  transform:rotate(-3deg);transform-origin:0 0;padding:62px 64px 0 64px;
  box-shadow:0 50px 90px rgba(0,0,0,.45),0 12px 24px rgba(0,0,0,.25)}
.card .t{display:flex;align-items:baseline;gap:22px;padding-bottom:24px;border-bottom:1.5px solid rgba(11,42,85,.12)}
.card .t .e{font-family:Corm;font-weight:600;font-size:52px}
.card .t .a{font-family:Naskh;font-weight:700;font-size:38px;direction:rtl;color:#0E7FA0}
.qrow{display:flex;align-items:center;gap:22px;padding:19px 0;border-bottom:1px solid rgba(11,42,85,.08)}
.qrow .n{flex:none;width:46px;height:46px;border-radius:50%;background:#06182E;color:#EEF3F6;display:flex;align-items:center;justify-content:center;font-family:Man;font-weight:700;font-size:20px}
.qrow .e{font-family:Man;font-weight:600;font-size:27px;width:400px}
.qrow .a{font-family:Plex;font-weight:500;font-size:27px;direction:rtl;color:#3A4E66}
.pin{position:absolute;z-index:4;left:560px;top:196px}
.shadowpin{position:absolute;z-index:3;left:572px;top:236px;width:60px;height:24px;border-radius:50%;background:rgba(0,0,0,.35);filter:blur(8px)}
.p4h{position:absolute;z-index:3;left:88px;right:88px;top:800px}
.p4h .h1{font-family:Corm;font-weight:500;font-size:76px;line-height:1;letter-spacing:-.01em}
.p4h .h1 i{font-style:italic;color:#1FB6D3}
.p4h .ar{font-family:Naskh;font-weight:700;font-size:48px;line-height:1.45;direction:rtl;text-align:right;margin-top:18px}
.lab{position:absolute;z-index:3;left:88px;top:860px;font-family:Man;font-weight:500;font-size:22px;color:#1FB6D3;display:flex;gap:14px;align-items:center}
.lab .a{font-family:Plex;color:#9FB0C2}
</style>"""
PIN = """<svg class="pin" width="84" height="96" viewBox="0 0 84 96"><defs><radialGradient id="pg" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#7FDDEE"/><stop offset=".55" stop-color="#1FB6D3"/><stop offset="1" stop-color="#0B6F8C"/></radialGradient></defs>
<path d="M42 58 L44 92" stroke="#9FB0C2" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="42" cy="52" rx="22" ry="8" fill="#0B6F8C"/><rect x="28" y="24" width="28" height="28" rx="6" fill="url(#pg)"/>
<ellipse cx="42" cy="22" rx="30" ry="14" fill="url(#pg)"/><ellipse cx="34" cy="17" rx="9" ry="4" fill="#fff" opacity=".45"/></svg>"""
QS = [("Do I need to fast?", "هل يجب أن أكون صائمًا؟"),
      ("When are results ready?", "متى تكون النتائج جاهزة؟"),
      ("Do I need an appointment?", "هل أحتاج إلى موعد؟")]
rows = "".join(f'<div class="qrow"><div class="n">{i+1}</div><div class="e">{e}</div><div class="a">{a}</div></div>' for i,(e,a) in enumerate(QS))
SLIDES["p4_lab"] = page("dark", BASE + P4 + header() + f"""
<div class="card"><div class="t"><span class="e">Before your test</span><span class="a">قبل التحليل</span></div>{rows}<div style="display:flex;gap:12px;align-items:center;margin-top:26px;font-family:Man;font-weight:600;font-size:21px;color:#0E7FA0">Pinned to the top of your profile<span style="font-family:Plex;font-weight:500;color:#6B7F95;direction:rtl">مثبّت أعلى حسابك</span></div></div>
<div class="shadowpin"></div>{PIN}
<div class="p4h"><div class="h1">Three questions<br>every lab hears.<br><i>Answer them once.</i></div>
<div class="ar">ثلاثة أسئلة يسمعها كل مخبر.<br>أجب عنها مرّة واحدة، وثبّتها.</div></div>
<div style="flex:1"></div>""" + FOOTER)

# ---------- P2: carousel, three videos (viewfinder) ----------
VF = """<style>
.vf{position:absolute;border-radius:22px;overflow:hidden}
.vf .c{position:absolute;width:44px;height:44px;border-color:currentColor;border-style:solid}
.vf .c1{left:18px;top:18px;border-width:3px 0 0 3px;border-radius:10px 0 0 0}
.vf .c2{right:18px;top:18px;border-width:3px 3px 0 0;border-radius:0 10px 0 0}
.vf .c3{left:18px;bottom:18px;border-width:0 0 3px 3px;border-radius:0 0 0 10px}
.vf .c4{right:18px;bottom:18px;border-width:0 3px 3px 0;border-radius:0 0 10px 0}
.vf .g{position:absolute;inset:0;background:
  linear-gradient(90deg,transparent calc(33.33% - .5px),currentColor calc(33.33% - .5px),currentColor calc(33.33% + .5px),transparent calc(33.33% + .5px),transparent calc(66.66% - .5px),currentColor calc(66.66% - .5px),currentColor calc(66.66% + .5px),transparent calc(66.66% + .5px)),
  linear-gradient(0deg,transparent calc(33.33% - .5px),currentColor calc(33.33% - .5px),currentColor calc(33.33% + .5px),transparent calc(33.33% + .5px),transparent calc(66.66% - .5px),currentColor calc(66.66% - .5px),currentColor calc(66.66% + .5px),transparent calc(66.66% + .5px));opacity:.16}
.vf .rec{position:absolute;left:40px;top:40px;display:flex;align-items:center;gap:10px;font-family:Man;font-weight:600;font-size:20px;font-variant-numeric:tabular-nums}
.vf .rec b{width:14px;height:14px;border-radius:50%;background:#E0675A;display:block}
.vf .tc{position:absolute;right:40px;top:40px;font-family:Man;font-weight:500;font-size:20px;opacity:.8;font-variant-numeric:tabular-nums}
.vf svg.art{position:absolute;left:0;top:0;width:100%;height:100%}
.vfd{background:linear-gradient(170deg,#0F3361,#071C36);color:#EEF3F6;box-shadow:0 40px 90px rgba(0,0,0,.5),0 0 0 1.5px rgba(159,176,194,.3)}
.vfl{background:linear-gradient(170deg,#0F3361,#06182E);color:#EEF3F6;box-shadow:0 40px 80px rgba(11,42,85,.28)}
.cv .h1{font-family:Corm;font-weight:500;font-size:96px;line-height:.98;letter-spacing:-.01em}
.cv .h1 i{font-style:italic;color:#1FB6D3}
.cv .ar{font-family:Naskh;font-weight:700;font-size:54px;line-height:1.5;direction:rtl;text-align:right;margin-top:24px}
.iv .num{font-family:Corm;font-weight:500;font-size:150px;line-height:.8;color:#0E7FA0;font-variant-numeric:lining-nums}
.iv .e{font-family:Corm;font-weight:500;font-size:64px;line-height:1;margin-top:26px;font-variant-numeric:lining-nums}
.iv .a{font-family:Naskh;font-weight:700;font-size:44px;line-height:1.5;direction:rtl;text-align:right;margin-top:16px;color:#0B2A55}
.iv .p{font-family:Man;font-size:24px;line-height:1.5;color:#3A4E66;margin-top:30px}
.iv .pa{font-family:Plex;font-size:24px;line-height:1.7;direction:rtl;text-align:right;color:#3A4E66;margin-top:12px;text-wrap:balance}
.iv .tip{display:flex;flex-direction:column;gap:4px;margin-top:30px;padding:14px 22px;border-radius:16px;border-left:3px solid #0E7FA0;background:#E3EEF4;font-family:Man;font-weight:600;font-size:20px;color:#0B2A55}
.iv .tip .a2{font-family:Plex;font-weight:500;color:#4A5E76;direction:rtl;text-align:right}
</style>"""

def vf(cls, style, art, tc="00:00:30"):
    return (f'<div class="vf {cls}" style="{style}"><div class="g"></div>{art}'
            f'<div class="c c1"></div><div class="c c2"></div><div class="c c3"></div><div class="c c4"></div>'
            f'<div class="rec"><b></b>REC</div><div class="tc">{tc}</div></div>')

S = 'stroke="#1FB6D3" fill="none" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
S2 = 'stroke="#9FB0C2" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".7"'
# 1: the answer - bust silhouette + question bubble (viewBox 400x700)
ART1 = f"""<svg class="art" viewBox="0 0 400 700" preserveAspectRatio="xMidYMid meet">
<circle cx="200" cy="330" r="62" {S}/><path d="M90 560 C 100 450 150 412 200 412 C 250 412 300 450 310 560" {S}/>
<path d="M232 150 h110 a22 22 0 0 1 22 22 v58 a22 22 0 0 1 -22 22 h-62 l-26 26 v-26 h-22 a22 22 0 0 1 -22 -22 v-58 a22 22 0 0 1 22 -22z" {S2}/>
<text x="287" y="222" text-anchor="middle" font-family="Corm" font-size="64" fill="#9FB0C2" opacity=".9">?</text>
<line x1="60" y1="600" x2="340" y2="600" {S2}/></svg>"""
# 2: room tour - corridor perspective with door and walking path
ART2 = f"""<svg class="art" viewBox="0 0 400 700" preserveAspectRatio="xMidYMid meet">
<path d="M40 150 L150 260 L250 260 L360 150" {S2}/><path d="M40 600 L150 470 L250 470 L360 600" {S2}/>
<path d="M150 260 V470 M250 260 V470" {S2}/>
<rect x="172" y="300" width="56" height="170" rx="4" {S}/><circle cx="217" cy="388" r="3.5" fill="#1FB6D3"/>
<path d="M200 640 C 200 590 190 540 200 492" {S} stroke-dasharray="2 14"/>
<path d="M186 512 L200 490 L214 512" {S}/></svg>"""
# 3: step by step - three numbered frames on a strip
ART3 = f"""<svg class="art" viewBox="0 0 400 700" preserveAspectRatio="xMidYMid meet">
<g font-family="Man" font-weight="700" font-size="30" fill="#1FB6D3" text-anchor="middle">
<rect x="70" y="150" width="260" height="120" rx="14" {S2}/><circle cx="118" cy="210" r="26" {S}/><text x="118" y="221">1</text><line x1="164" y1="196" x2="296" y2="196" {S2}/><line x1="164" y1="226" x2="256" y2="226" {S2}/>
<rect x="70" y="300" width="260" height="120" rx="14" {S2}/><circle cx="118" cy="360" r="26" {S}/><text x="118" y="371">2</text><line x1="164" y1="346" x2="296" y2="346" {S2}/><line x1="164" y1="376" x2="236" y2="376" {S2}/>
<rect x="70" y="450" width="260" height="120" rx="14" {S2}/><circle cx="118" cy="510" r="26" {S}/><text x="118" y="521">3</text><line x1="164" y1="496" x2="296" y2="496" {S2}/><line x1="164" y1="526" x2="270" y2="526" {S2}/>
</g></svg>"""

cover = f"""<div class="cv" style="position:relative;z-index:3;margin-top:64px">
<div class="h1">Three videos<br>you can film <i>this week,</i><br>with your phone.</div>
<div class="ar">ثلاثة فيديوهات تصوّرها<br>بهاتفك هذا الأسبوع.</div></div>
{vf('vfd','left:100px;top:790px;width:300px;height:400px;transform:rotate(-7deg);z-index:2',ART1,'00:00:30')}
{vf('vfd','left:390px;top:762px;width:300px;height:400px;z-index:3',ART2,'00:00:45')}
{vf('vfd','left:680px;top:790px;width:300px;height:400px;transform:rotate(7deg);z-index:2',ART3,'00:01:00')}"""
SLIDES["p2_carousel_1"] = page("dark", BASE + VF + header("1 / 5") + cover + '<div style="flex:1"></div>' + FOOTER)

ITEMS = [
 ("01", "The 30-second<br>answer", "جواب في ثلاثين ثانية",
  "Pick one question patients ask you every week and answer it to the camera, in plain words.",
  "اختر سؤالًا يطرحه عليك المرضى كل أسبوع، وأجب عنه أمام الكاميرا بكلمات بسيطة.",
  "Film facing a window", "صوّر مقابل نافذة", ART1, "00:00:30"),
 ("02", "The room<br>tour", "جولة في العيادة",
  "Walk slowly from the entrance to the consultation room, so a new patient knows the way before arriving.",
  "امشِ ببطء من المدخل إلى غرفة الاستشارة، ليعرف المريض الجديد الطريق قبل أن يصل.",
  "No patients in the frame", "دون مرضى في الصورة", ART2, "00:00:45"),
 ("03", "The session,<br>step by step", "الجلسة خطوة بخطوة",
  "Explain what happens at each step of a treatment session. Describe the process and leave results out.",
  "اشرح ما يحدث في كل خطوة من جلسة العلاج. صِف الإجراء، ولا تَعِد بنتائج.",
  "Three steps, one minute", "ثلاث خطوات في دقيقة", ART3, "00:01:00"),
]
for k, (n, e, a, p, pa, tip, tipa, art, tc) in enumerate(ITEMS):
    SLIDES[f"p2_carousel_{k+2}"] = page("light", BASE + VF + header(f"{k+2} / 5") + f"""
{vf('vfl','left:88px;top:226px;width:470px;height:960px',art,tc)}
<div class="iv" style="position:absolute;left:610px;right:88px;top:250px">
<div class="num">{n}</div><div class="e">{e}</div><div class="a">{a}</div>
<div class="p">{p}</div><div class="pa">{pa}</div>
<div class="tip"><span>{tip}</span><span class="a2">{tipa}</span></div></div>
<div style="flex:1"></div>""" + FOOTER)

SLIDES["p2_carousel_5"] = page("dark", BASE + VF + header("5 / 5") + f"""
<div class="vf" style="left:52px;top:222px;width:976px;height:980px;color:#1FB6D3;opacity:.55;overflow:visible"><div class="c c1"></div><div class="c c2"></div><div class="c c3"></div><div class="c c4"></div><div class="rec" style="left:auto;right:44px;top:44px;color:#EEF3F6"><b></b>REC</div></div>
<div class="cv" style="position:relative;z-index:3;margin-top:120px">
<div class="h1">One phone,<br>one window,<br><i>thirty seconds.</i></div>
<div class="ar">هاتف واحد، ونافذة،<br>وثلاثون ثانية.</div>
<div style="font-family:Man;font-size:28px;line-height:1.5;opacity:.82;margin-top:44px;max-width:820px">Save this for your next free half hour. If you'd like help planning or editing your videos, message us on WhatsApp.</div>
<div style="font-family:Plex;font-size:28px;line-height:1.7;opacity:.82;margin-top:14px;direction:rtl;text-align:right;text-wrap:balance">احفظ هذا المنشور لأول نصف ساعة فارغة. وإن أردت مساعدة في تخطيط فيديوهاتك أو مونتاجها، راسلنا على واتساب.</div>
<div class="cta" style="margin-top:46px">{ICON['wa'].replace('currentColor','#06182E').replace('<svg','<svg width="30" height="30"')}<span class="ln">+216 93 871 805</span></div></div>
<div style="flex:1"></div>""" + FOOTER)
