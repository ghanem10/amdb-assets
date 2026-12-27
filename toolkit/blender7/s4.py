import sys; sys.path.insert(0,'.'); from bl import *
sc=int(sys.argv[1]); spp=int(sys.argv[2])
reset(1080,1350,spp,sc,view='AgX',look='AgX - Medium Contrast',exposure=.7); world('#E8EFF5',.55)
# cyclorama: floor + curved back
pearl=bump(mat('pe','#E9EFF4',.6),30,.02)
bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object
verts=[];faces=[]; N=40
prof=[(y,0) for y in (-40,-10,0,4)]+[(4+6*math.sin(t*math.pi/2/N),6-6*math.cos(t*math.pi/2/N)) for t in range(1,N+1)]+[(10,30)]
for x in (-60,60):
    for y,z in prof: verts.append((x,y,z))
n=len(prof); faces=[(i,i+1,n+i+1,n+i) for i in range(n-1)]
mesh('cyc',verts,faces,pearl,True); bpy.data.objects.remove(o)
# text 2027
cu=bpy.data.curves.new('t','FONT'); cu.body='2027'; cu.font=bpy.data.fonts.load('/home/claude/amdb/b7/corm600_lnum.ttf')
cu.size=5.4; cu.extrude=1.1; cu.bevel_depth=.09; cu.bevel_resolution=6; cu.align_x='CENTER'; cu.space_character=1.04
t=bpy.data.objects.new('txt',cu); bpy.context.collection.objects.link(t)
t.rotation_euler=(math.radians(90),0,0); t.location=(0,1.2,0)
glass=mat('gl','#FFFFFF',.04,0,Transmission_Weight=1.0,IOR=1.45)
glass.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=hexc('#D6EEF4')
nt=glass.node_tree; v=nt.nodes.new('ShaderNodeVolumeAbsorption'); v.inputs['Color'].default_value=hexc('#7FCFE0'); v.inputs['Density'].default_value=.12
nt.links.new(v.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
cu.materials.append(glass)
# soft morning key, low from right: long shadows to the left
sun((-.82,.32,-.42),5.5,'#FFE0B8',angle=1.0); 
f=area((-16,-14,10),(0,1,2),14,600,'#C7DDF0')
b=area((0,8,14),(0,1,0),8,500,'#FFFFFF')
cam((0,-34,10.5),(0,1,1.8),85,fstop=4,focus=(0,1.2,2.5),shift=(0,-.03))
render('/home/claude/amdb/b7/p4.png')
