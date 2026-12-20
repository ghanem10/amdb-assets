import sys; sys.path.insert(0,'.'); from bl import *
which=sys.argv[1]; sc=int(sys.argv[2]); spp=int(sys.argv[3])
reset(1080,1350,spp,sc,view='Standard')
X=lambda p:(p-540)/100; Yy=lambda p:(675-p)/100
def rr(x0,y0,x1,y1,r,n=8):
    pts=[]
    for cx,cy,a0 in ((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):
        for k in range(n+1):
            a=math.radians(a0+90*k/n); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return pts
def rotpts(pts,c,deg):
    a=math.radians(-deg); return [(c[0]+(x-c[0])*math.cos(a)-(y-c[1])*math.sin(a),c[1]+(x-c[0])*math.sin(a)+(y-c[1])*math.cos(a)) for x,y in pts]
cards={}
def pm(c,r=.78):
    if c not in cards: cards[c]=bump(mat('p'+c,c,r),30,.06,6,.01)
    return cards[c]
def sheet(x,y,w,h,z,c,deg=0,r=10,th=.018):
    """px coords, top-left; deg clockwise like CSS"""
    ctr=(X(x+w/2),Yy(y+h/2)); return poly('s',rotpts(rr(X(x),Yy(y+h),X(x+w),Yy(y),r/100),ctr,deg),z,th,pm(c),.006)
def folder(x,y,w,h,tx,tw,c,c2,z,deg=0,th_=58):
    ctr=(X(x+w/2),Yy(y+h/2)); r=.16
    # back leaf with tab
    body=rr(X(x),Yy(y+h),X(x+w),Yy(y),r)
    # top edge runs from right to left: indexes 8 -> 9; insert tab
    t0,t1=X(tx),X(tx+tw); yt=Yy(y); H=th_/100; s=.22
    def sm(xa,xb,ya,yb,n=10): return [(xa+(xb-xa)*k/n, ya+(yb-ya)*(1-math.cos(math.pi*k/n))/2) for k in range(n+1)]
    tab=sm(t1,t1-s,yt,yt+H)+sm(t0+s,t0,yt+H,yt)
    pts=body[:9]+tab+body[9:]
    poly('fb',rotpts(pts,ctr,deg),z,.03,pm(c2),.008)
    return ctr
def key(p=1.0,dark=False):
    world('#DCE8F2',.12 if dark else .50)
    sun((.62,-.60,-.95),(2.1 if not dark else 2.0)*p,'#FFF6E6',9)
    area((9,-7,12),(1,-2,0),8,(300 if not dark else 150)*p,'#CFE4F6')
def desk(c): plane((0,0,0),60,60,bump(mat('desk',c,.7),7,.03,6,.02))
NAVY,CYAN,PEARL,PAPER='#123763','#2AA9C6','#F1EDE4','#FBFAF6'
def pen(x,y,deg,z=.16):
    a=math.radians(-deg); d=Vector((math.cos(a),math.sin(a),0)); o=Vector((X(x),Yy(y),z)); rot=d.to_track_quat('Z','Y').to_euler()
    nv=mat('pn','#0B2A55',.15,0,Coat_Weight=1.0); st=mat('ps','#DDE4EA',.15,1)
    def s(a0,a1,r,m,r2=None):
        q=cyl(o+d*((a0+a1)/2),r,a1-a0,m,.012,r2=r2); q.rotation_euler=rot
    s(-2.6,-.05,.15,nv); s(-.05,.06,.165,st); s(.06,2.0,.15,nv,.135); s(2.0,2.07,.14,st); s(2.07,2.5,.105,nv,.085); s(2.5,3.0,.075,st,.008)
    box(o+d*(-1.5)+Vector((0,0,.17)),(1.7,.07,.03),st,.012).rotation_euler=(0,0,-math.radians(deg))
def clip(x,y,deg,z):
    m=mat('cl','#C9D3DC',.18,1); a=math.radians(-deg)
    def arc(cx,cy,r,a0,a1,n=14): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*k/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
    P=[(.15,-.25)]+arc(0,.45,.15,0,180)+arc(.02,-.50,.17,180,360)[:]+[(.19,.2)]
    P=[(-.11,-.28)]+arc(0,.34,.11,180,0)+arc(-.035,-.46,.145,0,-180)+arc(0,.46,.18,180,0)+[(.18,-.30)]
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=.02; c.bevel_resolution=6
    sp=c.splines.new('POLY'); sp.points.add(len(P)-1)
    for q,(px,py) in zip(sp.points,P): q.co=(X(x)+px*math.cos(a)-py*math.sin(a),Yy(y)+px*math.sin(a)+py*math.cos(a),z,1)
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m)
if which=='c1':
    desk('#DCE6EE'); key()
    sheet(96,572,886,300,.05,PAPER,-.9); folder(48,622,984,800,88,270,NAVY,NAVY,.10,-.7)
    sheet(100,752,880,300,.17,PAPER,.7); folder(48,800,984,800,405,270,CYAN,CYAN,.22,.5)
    sheet(98,930,884,300,.29,PAPER,-.5); folder(48,978,984,800,722,270,PEARL,PEARL,.34,-.3)
elif which in('c2','c3','c4'):
    col={'c2':NAVY,'c3':CYAN,'c4':PEARL}[which]; desk({'c2':'#DCE6EE','c3':'#E1E9EF','c4':'#BFD3E2'}[which]); key()
    tx={'c2':118,'c3':405,'c4':692}[which]
    folder(64,624,952,566,tx,270,col,col,.04,0,64)
    sheet(112,668,856,500,.10,'#F3F0E8',.7); sheet(108,660,856,500,.14,PAPER,0)
    if which=='c2': pen(968,905,84,.34)
    if which=='c3':
        for i,(x,y,d) in enumerate(((706,640,5),(738,900,-4))): sheet(x,y,262,250,.2+.05*i,'#FFFFFF',d,6)
        clip(800,650,5,.30)
    if which=='c4':
        sheet(668,905,330,206,.2,'#FFFFFF',-5,14); clip(740,912,-5,.25)
elif which=='c5':
    desk('#052A63'); key(1.45,True)
    for r,c in enumerate((NAVY,CYAN,PEARL)):
        for k in range(4):
            c_={NAVY:'#2C5F98'}.get(c,c)
            sheet(88+k*230,586+r*146,214,132,.03,c_,(-.9,.6,-.4,.8)[(k+r)%4],12,.03)
cam((0,0,30),(0,0,0),ortho=13.5)
render(f'/home/claude/amdb/b6/{which}.png')
