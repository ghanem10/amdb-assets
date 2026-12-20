from tex import tex
rows=[("Last post","8 months ago","آخر منشور","قبل ثمانية أشهر"),("Opening hours","Not added","أوقات العمل","غير مضافة"),("Phone","Old number","الهاتف","رقم قديم"),("Website","None","الموقع","لا يوجد")]
r="".join(f'<div class=r><div><div class=k>{a}</div><div class=v>{b}</div></div><div class=ar><div class=k>{c}</div><div class=v>{d}</div></div></div>' for a,b,c,d in rows[:1])+"<div class=r></div>"
tex([("paper1",1800,2400,f"""<style>body{{background:#FBFAF6;color:#06182E;font-family:Man,Plex;padding:120px 500px 0 150px}}
.s{{height:170px;border:5px solid #0B2A55;border-radius:85px;display:flex;align-items:center;justify-content:space-between;padding:0 60px;font-size:60px;font-weight:600}}
.s .a{{font-family:Plex;font-weight:500;color:#4A5E76;direction:rtl}}
.n{{font-family:Corm;font-weight:600;font-size:120px;margin-top:100px}}.t{{font-size:44px;color:#6B7F95;margin:6px 0 60px}}
.r{{padding-left:105px!important;display:flex;justify-content:space-between;border-top:3px solid rgba(11,42,85,.16);padding:44px 0 175px}}
.k{{font-size:42px;color:#6B7F95;font-weight:500}}.v{{font-size:66px;font-weight:600;margin-top:6px;letter-spacing:-.01em}}.ar{{font-family:Plex;direction:rtl}}.ar .v{{font-weight:500;font-size:64px}}</style>
<div class=s><span>Dr. Your Name</span><span class=a>د. اسمك</span></div><div style="height:170px"></div>{r}""")])
