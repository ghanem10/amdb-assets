# waiting room: one chair, clock, window light. args: scale spp state
import sys; sys.path.insert(0,'.'); from bl import *
sc=int(sys.argv[1]); spp=int(sys.argv[2]); st=sys.argv[3]
reset(1242,2208,spp,sc,view='AgX',look='AgX - Medium High Contrast',exposure=.35)
wall=bump(mat('wall','#17365A',.75),8,.05); wall2=mat('slat','#142F50',.55)
floor=bump(mat('fl','#1B2F47',.42),3,.05)
plane((0,0,0),20,14,floor,rot=(0,0,0)); plane((0,1,5),20,12,wall,rot=(90,0,0))
# vertical slats on lower wall + rail
import random
for i in range(64): box((-5.1+i*.162,.96,.87),(.1,.08,1.50),wall2,.02,seg=2)
box((0,.93,1.66),(12,.14,.07),mat('rail','#1B3E66',.4),.02); box((0,.94,.07),(12,.12,.14),mat('sk','#1B3E66',.4),.02)
# chair
fab=bump(mat('fab','#EDE6D8',.9,Sheen_Weight=.5),140,.35,2,.01); wood=bump(mat('wd','#8A5A36',.4),14,.1,4,.01,(1,1,8)); brass=mat('br','#C7CDD3',.2,1)
Y=.05
def sq(loc,size,m,bev,rot=None):
    o=box(loc,size,m,bev,rot,seg=8); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1; return o
sq((0,Y,.50),(.80,.76,.17),fab,.07); sq((0,Y+.36,.92),(.80,.16,.72),fab,.07,(-9,0,0))
for x in (-.45,.45):
    box((x,Y-.30,.36),(.055,.055,.72),wood,.02,(4,0,0)); box((x,Y+.36,.42),(.055,.055,.84),wood,.02,(-8,0,0))
    box((x,Y+.02,.735),(.085,.80,.045),wood,.02); box((x,Y+.02,.40),(.04,.66,.05),wood,.015)
box((0,Y-.33,.40),(.88,.04,.05),wood,.015); box((0,Y+.36,.40),(.88,.04,.05),wood,.015)
# side table + vase
tw=mat('tb','#E8EDF2',.35)
cyl((1.02,.25,.56),.30,.035,tw,.012); cyl((1.02,.25,.28),.022,.55,brass); cyl((1.02,.25,.015),.19,.025,brass,.008)
cyl((1.07,.27,.66),.075,.17,mat('vs','#1FA9C4',.25,Coat_Weight=.6),.02,r2=.055)
lf=mat('lf','#3F7F72',.5)
random.seed(4)
for k in range(9):
    an=k*2.4; r=.10+.05*random.random(); h=.28+.16*random.random(); x,y=1.07+r*math.cos(an),.27+r*math.sin(an)*.6
    tube([(1.07,.27,.72),(1.07+.4*r*math.cos(an),.27,.72+h*.6),(x,y,.72+h)],.004,lf)
    o=sph((x,y,.72+h),.055,lf,(.55,.16,1.25)); o.rotation_euler=(0,math.radians(38)*math.cos(an),an*.2)
box((.96,.2,.585),(.2,.27,.014),mat('mg','#F7F4EE',.6),.003,(0,0,14)); box((.97,.2,.60),(.19,.26,.012),mat('mg2','#1FB6D3',.5),.003,(0,0,-6))
# clock (hands drawn later in the page)
C=Vector((0,.93,2.36))
cyl(C,.36,.07,mat('cf','#F7F4EE',.5),.01,(90,0,0)); torus(C+Vector((0,-.04,0)),.365,.03,mat('cr','#D5DDE5',.18,1),(90,0,0))
ink=mat('ink','#06182E',.5)
for k in range(12):
    an=math.radians(30*k); rr=.285; L=.075 if k%3==0 else .04
    box((rr*math.sin(an),.893,2.36+rr*math.cos(an)),(.016 if k%3==0 else .009,.004,L),ink,0,(0,30*k,0))
# light
if st=='dim':
    world('#7D9DBF',.26); area((-3.2,-3.2,4.2),(0,.4,.9),1.4,95,'#C3D9EE'); area((0,-5,3.5),(0,1,1.4),4,42,'#B4CCE4')
    s=area((0,-.6,4.6),(0,.1,.4),.5,75,'#E4EEF8',spread=70)
else:
    world('#8FA9C4',.32); area((-3.2,-3.2,4.2),(0,.4,.9),1.4,150,'#FFE9CC'); area((0,-5,3.5),(0,1,1.4),4,55,'#A9C6E6')
    s=area((0,-.6,4.6),(0,.1,.4),.5,230,'#FFE2B8',spread=75)
cam((0,-9.2,1.45),(0,.9,1.45),54,shift=(0,-.095))
from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.context.view_layer.update()
for n,p in (('clock',C+Vector((0,-.05,0))),('clockR',C+Vector((.36,-.05,0))),('seat',Vector((0,-.3,.55))),('foot',Vector((0,-.3,0))),('wallfloor',Vector((0,1,0)))):
    v=w2c(bpy.context.scene,bpy.context.scene.camera,p); print('PT',n,round(v.x*1080,1),round((1-v.y)*1920,1))
render(f'/home/claude/amdb/b6/room_{st}.png')
