import sys; sys.path.insert(0,'.'); from bl import *
sc=int(sys.argv[1]); spp=int(sys.argv[2])
reset(1080,1350,spp,sc,view='Standard'); world('#DCE8F2',.55)
table=bump(mat('t','#CFDBE6',.55),60,.04); plane((0,0,0),80,80,table)
# paper: 12 x 16
pap=img('p','/home/claude/amdb/b6/paper1.png',.8)
P=(1.2,-8.95); rot=-6
for i in range(3):
    plane((P[0]+.12*(2-i),P[1]-.1*(2-i),.02+i*.03),11.4,15.2,pap if i==2 else mat('pp%d'%i,'#F4F1EA',.8),rot=(0,0,rot+(2-i)*1.6))
L=Vector((-1.17,-5.5,1.35)); R=1.85
steel=mat('st','#C9D3DC',.16,1); navy=mat('nv','#0B2A55',.18,0,Coat_Weight=1.0)
torus(L,R+.1,.2,steel); torus(L+Vector((0,0,.12)),R+.02,.07,mat('st2','#8FA3B6',.1,1))
# biconvex lens
Rc=6.6; n=40; seg=128; vs=[]; fs=[]
def ring(r,z): 
    i=len(vs); vs.extend([(L.x+r*math.cos(2*math.pi*k/seg),L.y+r*math.sin(2*math.pi*k/seg),L.z+z) for k in range(seg)]); return i
h=lambda r: math.sqrt(Rc*Rc-r*r)-math.sqrt(Rc*Rc-R*R)
tops=[ring(R*j/n+1e-4,h(R*j/n)) for j in range(n+1)]; bots=[ring(R*j/n+1e-4,-h(R*j/n)-.02) for j in range(n+1)]
for a,b in zip(tops,tops[1:]): fs+= [(a+k,b+k,b+(k+1)%seg,a+(k+1)%seg) for k in range(seg)]
for a,b in zip(bots,bots[1:]): fs+= [(a+(k+1)%seg,b+(k+1)%seg,b+k,a+k) for k in range(seg)]
fs.append(tuple(tops[0]+k for k in range(seg))); fs.append(tuple(bots[0]+seg-1-k for k in range(seg)))
fs+=[(tops[-1]+k,bots[-1]+k,bots[-1]+(k+1)%seg,tops[-1]+(k+1)%seg) for k in range(seg)]
gl=mat('gl','#FFFFFF',0,0,Transmission_Weight=1.0,IOR=1.5)
gl.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(1.42,1.45,1.48,1)
le=mesh('lens',vs,fs,gl,True); le.visible_shadow=False
# handle toward lower right
a=math.radians(-24); d=Vector((math.cos(a),math.sin(a),.0))
def seg_(s,e,r,m,r2=None,bev=.05):
    c=L+d*((s+e)/2); o=cyl(c,r,e-s,m,bev,r2=r2); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
seg_(R+.2,R+1.0,.26,steel); seg_(R+1.0,R+1.25,.42,steel); seg_(R+1.25,R+9,.5,navy,bev=.15)
k=area((-9,5,14),(0,-5,0),4.5,2050,'#FFF8EE'); k.visible_glossy=False; k.visible_transmission=False
f=area((10,-2,12),(0,-4,0),9,420,'#CFE6F5'); f.visible_glossy=False

em=emis('e','#FFFFFF',3.6); dk=emis('d','#06182E',.6)
def card(loc,sx,sy,m):
    o=plane(loc,sx,sy,m); o.rotation_euler=(Vector((-1.2,-5.7,1.3))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    o.visible_diffuse=False; o.visible_shadow=False; o.visible_transmission=False; o.visible_camera=False; return o
card((-12,-1,6),2.2,9,em); card((1,9,9),8,1.4,em); card((3,-16,8),9,3,dk); card((-10,-9,7),4,7,dk)
cam((0,-9.5,21),(0,-2.35,0),62,shift=(0,-.022))
render('/home/claude/amdb/b6/p1.png')
