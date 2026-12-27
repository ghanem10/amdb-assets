import json,math
S="مريضٌ جديد يفتح حسابك على إنستغرام لأوّل مرّة. ماذا يرى أوّلًا؟ يرى آخر ما نشرت، وقد لا يكون أهمّ ما لديك. يتيح لك إنستغرام أن تثبّت ثلاثة منشورات في أعلى حسابك. الأوّل: من أنت، اختصاصك وعيادتك. الثاني: علاجاتك، بكلمات يفهمها المريض. الثالث: كيف يحجز، رقم الواتساب وأوقات العمل. هكذا يجد الزائر الجديد أجوبته قبل أن يسأل. في ألوي ميد ديجيتال بريدج، نكتب هذه المنشورات ونصمّمها بالعربية والإنجليزية. راسِلنا على واتساب."
sw=S.split(); tw=json.load(open('/home/claude/amdb/reel7/tr1.json'))['words']
assert len(sw)==len(tw),(len(sw),len(tw))
f=lambda ms:(ms/1000-.25)/1.08+.2
W=[(w,f(x['start_ms']),f(x['end_ms'])) for w,x in zip(sw,tw)]
phr=[];cur=[]
for i,(w,a,b) in enumerate(W):
    cur.append(i)
    if w[-1] in '.:،؟': phr.append(cur);cur=[]
if cur: phr.append(cur)
caps=[]
OV={'يتيح':[3,4,3],'في':[5]}
for ph in phr:
    n=len(ph);m=math.ceil(n/4);sz=[n//m+(1 if j<n%m else 0) for j in range(m)];k0=0
    if W[ph[0]][0] in OV and sum(OV[W[ph[0]][0]])==n: sz=OV[W[ph[0]][0]]
    for z in sz:
        c=ph[k0:k0+z];k0+=z; caps.append([W[c[0]][1],W[c[-1]][2]+.3,[[W[k][0],W[k][1]] for k in c]])
out=[];i=0
while i<len(caps):
    c=caps[i]
    if len(c[2])<=2 and i+1<len(caps) and len(c[2])+len(caps[i+1][2])<=5 and c[2][-1][0][-1] in ':':
        n=caps[i+1]; c=[c[0],n[1],c[2]+n[2]]; i+=1
    out.append(c);i+=1
for k in range(len(out)-1): out[k][1]=min(out[k][1],out[k+1][0]-.02)
out[-1][1]=60
json.dump(out,open('/home/claude/amdb/reel7/caps.json','w'),ensure_ascii=False)
for c in out: print(round(c[0],2),round(c[1],2),' '.join(w for w,_ in c[2]))
