import json,re
W=json.load(open('words.json'))
S="يسألك مريض في الرسائل: بكم الجلسة؟ والرد كلمة واحدة: اتصل بنا. فيبقى سؤاله بلا جواب. إليك ردًّا أفضل في ثلاثة أسطر. أولًا: اشكره على سؤاله. ثانيًا: اشرح له كيف يُحدَّد السعر، وما الذي تشمله الاستشارة. ثالثًا: اقترح عليه خطوة واحدة واضحة، موعدًا قريبًا أو اتصالًا قصيرًا. هكذا يحصل المريض على جواب، ويعرف الخطوة التالية. في ألوي ميد ديجيتال بريدج، نكتب ردودك الجاهزة بالعربية والإنجليزية. راسِلنا على واتساب.".split()
assert len(S)==len(W),(len(S),len(W))
import math
phr=[];cur=[]
for i,w in enumerate(S):
    cur.append(i)
    if w[-1] in '.:،؟' or i==len(S)-1: phr.append(cur); cur=[]
caps=[]
for ph in phr:
    n=len(ph); m=math.ceil(n/4); sz=[n//m+(1 if j<n%m else 0) for j in range(m)]; k0=0
    for z in sz:
        cur=ph[k0:k0+z]; k0+=z
        caps.append([W[cur[0]]['start_ms']/1000, W[cur[-1]]['end_ms']/1000+.3, [[S[k],W[k]['start_ms']/1000] for k in cur]])
for k in range(len(caps)-1): caps[k][1]=min(caps[k][1],caps[k+1][0]-.02)
caps[-1][1]=40
json.dump(caps,open('caps.json','w'),ensure_ascii=False)
for c in caps: print(round(c[0],2),round(c[1],2),' '.join(w for w,_ in c[2]))
