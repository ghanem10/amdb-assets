import bpy, math, sys
from mathutils import Vector
def hexc(h,a=1):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple([(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c]+[a])
def reset(w,h,spp=64,scale=100,view='AgX',look='None',exposure=0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp
    s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True
    s.cycles.max_bounces=8; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=scale
    s.view_settings.view_transform=view
    try: s.view_settings.look=look
    except Exception as e: print(e)
    s.view_settings.exposure=exposure
    s.render.image_settings.file_format='PNG'
    w_=bpy.data.worlds.new('W'); s.world=w_; w_.use_nodes=True
    return s
def world(c,strength):
    n=bpy.context.scene.world.node_tree.nodes.get('Background')
    n.inputs[0].default_value=hexc(c); n.inputs[1].default_value=strength
def mat(name,c='#ffffff',rough=.5,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=hexc(c); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items():
        a=a.replace('_',' ')
        if a in b.inputs: b.inputs[a].default_value=v
        else: print('no input',a)
    return m
def bump(m,scale=200,strength=.15,detail=4,dist=.02,stretch=None):
    nt=m.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping')
    if stretch: mp.inputs['Scale'].default_value=stretch
    nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector'])
    b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist
    nt.links.new(n.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']); return m
def emis(name,c,s):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=hexc(c); b.inputs['Emission Strength'].default_value=s; return m
def img(name,path,rough=.7,emit=0):
    m=mat(name,rough=rough); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); t.interpolation='Cubic'
    b=nt.nodes['Principled BSDF']; nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m
def fin(o,m=None,bev=0,seg=4,smooth=False,rot=None):
    if m: o.data.materials.append(m)
    if rot: o.rotation_euler=[math.radians(r) for r in rot]
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'
        smooth=True
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
        if bev:
            o.modifiers.new('wn','WEIGHTED_NORMAL').keep_sharp=True
    return o
def box(loc,size,m=None,bev=0,rot=None,seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev,seg,rot=rot)
def cyl(loc,r,d,m=None,bev=0,rot=None,r2=None,v=96):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=d,location=loc,vertices=v)
    o=bpy.context.object; fin(o,m,bev,rot=rot)
    if not bev:
        for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
def torus(loc,R,r,m=None,rot=None):
    bpy.ops.mesh.primitive_torus_add(location=loc,major_radius=R,minor_radius=r,major_segments=160,minor_segments=32)
    return fin(bpy.context.object,m,smooth=True,rot=rot)
def sph(loc,r,m=None,sc=None):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc,radius=r,segments=64,ring_count=32); o=bpy.context.object
    if sc: o.scale=sc
    return fin(o,m,smooth=True)
def plane(loc,sx,sy,m=None,rot=None):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc); o=bpy.context.object; o.scale=(sx,sy,1); return fin(o,m,rot=rot)
def mesh(name,verts,faces,m=None,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update(); o=bpy.data.objects.new(name,me)
    bpy.context.collection.objects.link(o); 
    bpy.context.view_layer.objects.active=o; return fin(o,m,smooth=smooth)
def poly(name,pts,z,th,m,bev=.0):
    """extruded 2D polygon"""
    n=len(pts); v=[(x,y,z) for x,y in pts]+[(x,y,z+th) for x,y in pts]
    f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    o=mesh(name,v,f,m)
    if bev: fin(o,None,bev,3)
    return o
def tube(pts,r,m,res=12,cyclic=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.resolution_u=res
    sp=c.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_cyclic_u=cyclic
    for b,p in zip(sp.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def area(loc,target,size,power,c='#ffffff',size_y=None,spread=180):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=hexc(c)[:3]; l.size=size; l.spread=math.radians(spread)
    if size_y: l.shape='RECTANGLE'; l.size_y=size_y
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def sun(direction,power,c='#ffffff',angle=2):
    l=bpy.data.lights.new('s','SUN'); l.energy=power; l.color=hexc(c)[:3]; l.angle=math.radians(angle)
    o=bpy.data.objects.new('s',l); bpy.context.collection.objects.link(o); o.rotation_euler=Vector(direction).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,target,lens=50,ortho=None,fstop=None,focus=None,shift=(0,0)):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc
    d=Vector(target)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); c.lens=lens; c.shift_x,c.shift_y=shift
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(Vector(focus)-Vector(loc)).length if focus else d.length
    bpy.context.scene.camera=o; return o
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True); print('done',path)
