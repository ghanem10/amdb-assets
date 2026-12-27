import sys; sys.path.insert(0,'.'); from bl import *
sc=int(sys.argv[1]); spp=int(sys.argv[2])
reset(1080,1350,spp,sc,view='AgX',look='AgX - Medium High Contrast'); world('#0A1A30',.25)
desk=bump(mat('desk','#132B4A',.32,0,Coat_Weight=.35,Coat_Roughness=.2),40,.03)
plane((0,0,0),200,200,desk)
# badge: 6 x 9, thickness .08, lying rotated
B=(-.4,1.2,0); rot=-9
card=box((B[0],B[1],.06),(6,9,.08),mat('edge','#F3F1EB',.45),bev=.25,rot=(0,0,rot))
top=plane((B[0],B[1],.101),5.62,8.62,img('bd','/home/claude/amdb/b7/badge.png',.42),rot=(0,0,rot))
# clear sleeve sheen
sl=plane((B[0],B[1],.13),6.1,9.1,mat('sl','#ffffff',.08,0,Transmission_Weight=1.0,IOR=1.45),rot=(0,0,rot)); sl.visible_shadow=False
# clip + lanyard from slot toward top-right, off frame
a=math.radians(rot); up=Vector((-math.sin(a),math.cos(a),0)); slot=Vector(B)+up*4.05+Vector((0,0,.15))
steel=mat('st','#C9D3DC',.18,1)
box(tuple(slot+up*.35),(1.6,.9,.12),steel,bev=.08,rot=(0,0,rot))
cy=mat('cy','#1FB6D3',.55,0,Sheen_Weight=.4); 
tube([tuple(slot+up*.9+Vector((0,0,.1))),tuple(slot+up*2.6+Vector((0,0,.12))),(1.8,10.6,.12),(4.5,14,.12),(8,22,.12)],.05,cy)
o=bpy.context.collection.objects[-1]; o.data.bevel_depth=0; o.data.extrude=.55; o.data.twist_mode='MINIMUM'
for p in o.data.splines[0].bezier_points: p.tilt=math.pi/2
o.data.extrude=.42
# props, out of focus behind
cer=mat('cer','#E9E6DF',.25)
cup=cyl((-7.5,12.5,2.2),2.0,4.4,cer,bev=.12); 
torus((-5.4,12.5,2.4),.95,.22,cer,rot=(90,0,0))
cyl((-7.5,12.5,4.3),1.82,.2,mat('cof','#2B1A10',.1))
nb=box((9.8,6.5,.35),(7,9.5,.7),mat('nb','#0B2A55',.55),bev=.15,rot=(0,0,8))
pot=cyl((9,18,2),1.9,4,mat('pot','#DCD6CA',.5),bev=.15,r2=1.5)
leaf=mat('lf','#2F5A45',.5)
import random; random.seed(3)
for i in range(26):
    t=random.uniform(0,6.28); r=random.uniform(.3,2.6); z=random.uniform(4.2,8.5)
    s=sph((9+r*math.cos(t),18+r*math.sin(t),z),.9,leaf,sc=(1,.45,.2)); s.rotation_euler=(random.uniform(0,3),random.uniform(0,3),t)
# sun through blinds: slats between sun and desk
sdir=Vector((.55,-.35,-.76)).normalized()
sun(tuple(sdir),6.5,'#FFD9A8',angle=.6)
slm=mat('sl2','#000000',.9)
for i in range(-9,10):
    c=Vector((0,0,0))-sdir*30+Vector((0,0,0)); 
    o=box((c.x,c.y+i*2.3+.6,c.z),(60,.75,.05),slm); o.visible_camera=False; o.visible_glossy=False
k=area((-14,-8,16),(0,2,0),12,380,'#9FC2E6'); k.visible_glossy=False
r=area((10,24,10),(0,2,0),8,450,'#CFE6F5')
cam((0,-15,23),(-.2,2.6,0),58,fstop=1.6,focus=(B[0],B[1]+1,0))
render('/home/claude/amdb/b7/p1.png')
