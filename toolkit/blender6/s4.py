# clinic doorway at night
import sys; sys.path.insert(0,'.'); from bl import *
import random
sc=int(sys.argv[1]); spp=int(sys.argv[2])
reset(1080,1350,spp,sc,view='AgX',look='AgX - Medium High Contrast',exposure=.45)
world('#5B86BA',.24)
wall=bump(mat('wall','#1A3658',.85),5,.25,8,.03); trim=mat('trim','#24486F',.6); stone=bump(mat('stone','#6D86A0',.7),9,.12,6,.02); ground=bump(mat('gr','#22374F',.32),6,.12,6,.02)
dark=mat('dk','#0B2240',.35,Coat_Weight=.5); steel=mat('st','#D5DDE5',.18,1)
plane((0,-4,0),30,14,ground)
DW,DH,X=1.25,2.75,.55  # opening half? width, height, centre x
Z0=.36
# wall with opening
box((X-DW/2-5,.15,5),(10,.3,10),wall); box((X+DW/2+5,.15,5),(10,.3,10),wall); box((X,.15,Z0+DH+3.45),(DW,.3,6.9),wall); box((X,.15,Z0/2),(DW,.3,Z0),wall)
# frame
for s in (-1,1): box((X+s*(DW/2+.07),-.03,Z0+DH/2),(.16,.14,DH+.02),trim,.012)
box((X,-.03,Z0+DH+.08),(DW+.30,.16,.16),trim,.012); box((X,-.22,Z0+DH+.22),(DW+.75,.5,.08),trim,.015)
# steps
box((X,-.35,Z0/2+.09),(DW+1.0,.75,.18),stone,.02); box((X,-.6,.09),(DW+1.6,1.35,.18),stone,.02)
# room inside
warm=mat('in','#F3E7D3',.8); 
box((X,3.2,Z0+1.5),(4,.1,4),warm); box((X-1.6,1.7,Z0+1.5),(.1,3,4),warm); box((X+1.6,1.7,Z0+1.5),(.1,3,4),warm); box((X,1.7,Z0-.03),(3.3,3.1,.06),mat('inf','#B98F63',.4)); box((X,1.7,Z0+3.2),(3.3,3.1,.06),warm)
# reception desk + picture + plant inside
box((X+.22,2.3,Z0+.5),(1.1,.5,1.0),mat('desk','#1370A8',.45),.03); box((X+.22,2.3,Z0+1.02),(1.2,.6,.05),mat('dt','#F7F4EE',.3),.015)

fr=mat('fr','#8A5A36',.4); box((X-.22,3.12,Z0+1.78),(.44,.04,.60),fr,.01); box((X-.22,3.095,Z0+1.78),(.37,.02,.53),mat('ar','#123862',.5)); cyl((X-.22,3.08,Z0+1.70),.11,.01,mat('ar2','#1FB6D3',.5),rot=(90,0,0))
cyl((X+.28,2.2,Z0+2.45),.006,.9,steel); cyl((X+.28,2.2,Z0+1.98),.21,.20,mat('pd','#0B2A55',.35),r2=.05); sph((X+.28,2.2,Z0+1.90),.075,emis('bl','#FFE7C4',7))
cyl((X+.60,2.2,Z0+1.12),.05,.15,mat('v','#F7F4EE',.4),.015)
for q in range(5): tube([(X+.60,2.2,Z0+1.2),(X+.60+(q-2)*.04,2.2,Z0+1.36),(X+.60+(q-2)*.09,2.2,Z0+1.45+.03*(q%2))],.006,mat('g','#3F7F72',.5))
for q in range(9): box((X-.28+q*.125,2.045,Z0+.5),(.02,.03,.94),mat('ds','#0F5E90',.5),.006)
# door leaf opened inward, glass panel
#leaf=box((X-DW/2+.10,.75,Z0+DH/2),(.06,1.15,DH-.02),dark,.012)
#cyl((X-DW/2+.17,1.16,Z0+1.2),.018,.5,steel)
# wall lamp + plaque
lx=X-DW/2-.85
cyl((lx,-.10,2.75),.035,.2,steel,rot=(90,0,0)); cyl((lx,-.20,2.75),.085,.34,emis('lamp','#FFDFB0',9),.03); cyl((lx,-.20,2.93),.095,.03,steel,.008); cyl((lx,-.20,2.57),.095,.03,steel,.008)
area((lx-.1,-.75,2.75),(lx-.1,0,1.6),.3,30,'#FFD9A6')
box((lx-.1,-.02,1.62),(1.22,.05,.86),mat('plb','#D5DDE5',.25,1),.015)
pm=img('plq','/home/claude/amdb/b6/plaque.png',.45); plane((lx-.1,-.051,1.62),1.16,.80,pm,rot=(90,0,0))
# planters
pot=mat('pot','#DDE5EC',.5); lf=mat('lf','#2F6B60',.55)
random.seed(7)
for px,s in ((X+DW/2+.62,1.0),(X-DW/2-.62-.0,.0)):
    if not s: continue
    cyl((px,-.45,.18+.26),.2,.52,pot,.03,r2=.27)
    for k in range(230):
        th=random.random()*6.283; ph=math.acos(2*random.random()-1); r=.44*(.75+.25*random.random())
        c=(px+r*math.sin(ph)*math.cos(th),-.45+r*math.sin(ph)*math.sin(th),1.10+r*math.cos(ph)*1.05)
        o=sph(c,.085,lf,(1,.28,.7)); o.rotation_euler=(random.random()*3,random.random()*3,random.random()*3)
    sph((px,-.45,1.10),.34,mat('lf2','#1E4C46',.7)); cyl((px,-.45,.8),.03,.5,mat('tr','#6B4A30',.7))
# light
area((X,1.6,Z0+3.1),(X,1.5,0),2.4,95,'#FFDDB0')
k=area((X+.1,2.3,Z0+2.5),(X-.25,-3.0,-.2),1.0,170,'#FFD7A3',spread=80); k.visible_camera=False
area((-6,-9,9),(0,0,1.5),5,620,'#7FA8DA')
cam((-.35,-9.4,1.55),(-.35,0,2.02),43.5,shift=(0,.045))
render('/home/claude/amdb/b6/door.png')
