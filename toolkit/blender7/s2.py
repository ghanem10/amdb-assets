import sys; sys.path.insert(0,'.'); from bl import *
var=sys.argv[1]; sc=int(sys.argv[2]); spp=int(sys.argv[3])
reset(1000,1250,spp,sc,view='AgX',look='AgX - Medium High Contrast' if var!='lamp' else 'None',exposure=0 if var!='lamp' else -.6)
world('#DCE8F2',.15 if var!='lamp' else .01)
wall=bump(mat('wall','#EDE8DF',.85),8,.02)
floor=bump(mat('floor','#C9AE8C',.45),3,.05,stretch=(1,8,1))
# room: floor x[-2.5,2.5] y[-3,2]; back wall at y=2; left wall at x=-2 with window
plane((0,0,0),8,10,floor); plane((0,0,3.0),8,10,mat('ceil','#F2EFE9',.9),rot=(180,0,0))
box((0,2.05,1.5),(8,.1,3),wall)
# left wall with window hole x=-2, window y in [-.2,1.4], z in [.8,2.3]
for (yc,ys,zc,zs) in [(-2,4.0,1.5,3),(1.75,.5,1.5,3),(.6,1.6,.4,.8),(.6,1.6,2.65,.7)]:
    box((-2.05,yc,zc),(.1,ys,zs),wall)
frame=mat('fr','#F6F4EF',.4)
for (yc,zc,ys,zs) in [(.6,.8,1.7,.06),(.6,2.3,1.7,.06),(-.22,1.55,.06,1.56),(1.42,1.55,.06,1.56),(.6,1.55,.04,1.5)]:
    box((-2.02,yc,zc),(.12,ys,zs),frame)
win=plane((-2.04,.6,1.55),1.6,1.5,mat('wg','#ffffff',0,0,Transmission_Weight=1.0,IOR=1.0),rot=(0,90,0)); win.visible_shadow=False
box((2.25,0,1.5),(.1,10,3),wall)
skirting=box((0,1.99,.05),(8,.03,.1),frame)
# armchair (navy upholstery)
up=bump(mat('up','#0B2A55',.8,0,Sheen_Weight=.2),120,.08)
C=(.25,1.05)
box((C[0],C[1],.28),(1.0,.9,.36),up,bev=.06)       # seat base
box((C[0],C[1]-.02,.52),(.86,.8,.14),up,bev=.06)    # cushion
box((C[0],C[1]+.42,.85),(1.0,.18,.85),up,bev=.07)   # back
box((C[0]-.47,C[1],.62),(.16,.9,.48),up,bev=.06); box((C[0]+.47,C[1],.62),(.16,.9,.48),up,bev=.06)
wood=mat('wd','#7A5536',.4)
for dx in (-.42,.42):
    for dy in (-.38,.38): cyl((C[0]+dx,C[1]+dy,.05),.025,.1,wood)
# side table + plant
T=(-1.15,1.25)
cyl((T[0],T[1],.6),.32,.04,mat('tt','#F3F1EC',.3),bev=.01); cyl((T[0],T[1],.3),.03,.58,mat('ml','#B9A57E',.25,1))
cyl((T[0],T[1],.02),.2,.03,mat('ml2','#B9A57E',.25,1))
cyl((T[0]+.05,T[1],.75),.11,.26,mat('pot','#DCD6CA',.5),bev=.02,r2=.09)
import random; random.seed(5); leaf=mat('lf','#3B6A50',.5)
for i in range(22):
    t=random.uniform(0,6.28); r=random.uniform(.02,.22); z=random.uniform(.9,1.3)
    s=sph((T[0]+.05+r*math.cos(t),T[1]+r*math.sin(t),z),.09,leaf,sc=(1,.4,.15)); s.rotation_euler=(random.uniform(0,3),random.uniform(0,3),t)
# art on wall
box((.25,1.99,1.75),(.8,.03,.8),mat('af','#F6F4EF',.4),bev=.005)
plane((.25,1.97,1.75),.68,.68,mat('ap','#E4ECF3',.7),rot=(90,0,0))
cyl((.25,1.96,1.75),.2,.01,mat('ac','#1FB6D3',.5),rot=(90,0,0))
# floor lamp right
lm=mat('lm','#1D2B3D',.3,1)
cyl((1.45,1.45,.01),.18,.02,lm); cyl((1.45,1.45,.8),.015,1.6,lm)
sh=cyl((1.45,1.45,1.62),.22,.3,mat('shd','#F1E9DA',.7,0,Transmission_Weight=.3),r2=.15)
if var=='lamp':
    l=bpy.data.lights.new('p','POINT'); l.energy=60; l.color=hexc('#FFC98A')[:3]; l.shadow_soft_size=.1
    o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=(1.45,1.45,1.55)
    l2=bpy.data.lights.new('c','POINT'); l2.energy=90; l2.color=hexc('#FFD29A')[:3]
    o2=bpy.data.objects.new('c',l2); bpy.context.collection.objects.link(o2); o2.location=(0,0,2.9)
    # blind closed
    plane((-2.0,.6,1.55),1.6,1.5,mat('bl','#D9D2C4',.9),rot=(0,90,0))
else:
    sun((.7,-.3,-.6),5.0,'#FFF1DE',angle=3)
    area((-3.2,.6,1.6),(0,.6,1.0),1.6,900,'#DDEBFA',size_y=1.5)
    area((2,-3,2.4),(0,1,1),3,120,'#F4F0EA')
if var=='clutter':
    card=mat('cb','#B89466',.8); pap=mat('pp','#FAFAF7',.7)
    box((T[0]-.05,T[1]-.1,.66),(.3,.22,.08),pap,rot=(0,0,12))
    box((T[0]+.12,T[1]-.15,.7),(.18,.12,.16),card,rot=(0,0,-20))
    cyl((T[0]-.18,T[1]+.08,.73),.035,.22,mat('bt','#E8F1F7',.1,0,Transmission_Weight=.8))
    box((C[0]+.1,C[1]-.1,.62),(.34,.26,.06),pap,rot=(0,0,25)); box((C[0]-.1,C[1]-.15,.64),(.3,.22,.03),mat('fo','#E9C46A',.6),rot=(0,0,-10))
    box((1.0,.55,.2),(.45,.4,.4),card,rot=(0,0,8),bev=.01); box((1.05,.5,.48),(.35,.3,.16),card,rot=(0,0,-6),bev=.01)
    tube([(-1.3,1.95,.05),(-.9,1.4,.01),(-.4,.6,.01),(.2,.3,.01),(1.3,1.9,.02)],.008,mat('ca','#111111',.4))
    box((1.0,.55,.62),(.3,.26,.2),card,rot=(0,0,14),bev=.01)
    box((-.6,.2,.01),(.32,.24,.005),pap,rot=(0,0,30)); box((-.4,.05,.01),(.3,.22,.005),pap,rot=(0,0,-15))
    box((C[0]+.46,C[1]-.1,.9),(.2,.7,.06),mat('jk','#3A3F45',.9),rot=(0,0,4),bev=.02)
    box((-.75,.9,.2),(.36,.18,.4),mat('bag','#2A3340',.7),rot=(0,0,20),bev=.05)
    for k in range(4): cyl((T[0]+.15-k*.07,T[1]+.12,.7),.025,.14,mat('b%d'%k,'#F4F4F2',.3))
    tube([(-1.1,1.25,.6),(-1.0,1.6,.3),(-.95,1.95,.1)],.006,mat('ca2','#F2F2F2',.4))
if var=='tilt':
    c=cam((-.3,-2.6,2.35),(0.2,1.1,.55),18)
    c.rotation_euler.rotate_axis('Z',math.radians(0)); 
    import mathutils; c.rotation_euler=(c.rotation_euler.to_matrix()@mathutils.Matrix.Rotation(math.radians(7),3,'Z')).to_euler()
else:
    cam((-.1,-2.3,1.35),(-.1,1,1.15),26)
render(f'/home/claude/amdb/b7/room_{var}.png')
