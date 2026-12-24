"""Building blocks for photorealistic book covers, path traced with Blender's Cycles.

A book's scene file is run by render.py with every name here already defined. It builds the
scene, sets the camera with look(), and names its brightest light source 'star' if it wants
glare added. Portrait, 2:3. Add objects, don't draw lettering: cover.py does that.
"""
import math
import random

import bmesh
import bpy
from mathutils import Euler, Vector, noise

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
R = random.Random(8)


def nodes(mat):
    mat.use_nodes = True
    t = mat.node_tree
    t.nodes.clear()
    return t, t.nodes.new, t.links.new

def principled(name, **kw):
    m = bpy.data.materials.new(name)
    t, new, link = nodes(m)
    b = new('ShaderNodeBsdfPrincipled'); o = new('ShaderNodeOutputMaterial')
    for k, v in kw.items():
        b.inputs[k.replace('_', ' ')].default_value = v
    link(b.outputs[0], o.inputs[0])
    return m

def emit(name, color, strength):
    m = bpy.data.materials.new(name)
    t, new, link = nodes(m)
    e = new('ShaderNodeEmission'); o = new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    link(e.outputs[0], o.inputs[0])
    return m

def rock_material(base, dark, scale, bump):
    m = bpy.data.materials.new('rock')
    t, new, link = nodes(m)
    tc = new('ShaderNodeTexCoord'); n = new('ShaderNodeTexNoise'); v = new('ShaderNodeTexVoronoi')
    n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 15; n.inputs['Roughness'].default_value = .72
    v.inputs['Scale'].default_value = scale * 2.3
    ramp = new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = .38; ramp.color_ramp.elements[0].color = (*dark, 1)
    ramp.color_ramp.elements[1].position = .68; ramp.color_ramp.elements[1].color = (*base, 1)
    b = new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = .93
    bp = new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .12
    bp2 = new('ShaderNodeBump'); bp2.inputs['Strength'].default_value = bump; bp2.inputs['Distance'].default_value = .06
    o = new('ShaderNodeOutputMaterial')
    link(tc.outputs['Object'], n.inputs['Vector']); link(tc.outputs['Object'], v.inputs['Vector'])
    link(n.outputs['Fac'], ramp.inputs['Fac']); link(ramp.outputs['Color'], b.inputs['Base Color'])
    link(n.outputs['Fac'], bp.inputs['Height']); link(v.outputs['Distance'], bp2.inputs['Height'])
    link(bp.outputs['Normal'], bp2.inputs['Normal']); link(bp2.outputs['Normal'], b.inputs['Normal'])
    link(b.outputs[0], o.inputs[0])
    return m

def add(obj):
    sc.collection.objects.link(obj); return obj

def mesh_obj(name, bm, mat, smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(mat)
    for p in me.polygons: p.use_smooth = smooth
    return me

def rock(radius, sub, rough, craters, mat, seed, loc, squash=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    r = random.Random(seed)
    cr = [(Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(), r.uniform(.05, .34) * r.random() + .04) for _ in range(craters)]
    off = Vector((seed * 3.1, seed * 1.7, seed))
    for v in bm.verts:
        p = v.co.normalized()
        h = 1 + rough * noise.fractal(p * 1.6 + off, 1.0, 2.0, 7) + rough * .25 * noise.fractal(p * 7 + off, .9, 2.1, 5)
        for c, s in cr:
            d = (p - c).length / s
            if d < 1.4:
                h += s * (.09 * (d * d - 1) if d < 1 else .0) + s * .07 * math.exp(-((d - 1) / .18) ** 2)
        v.co = Vector((p.x * squash[0], p.y * squash[1], p.z * squash[2])) * h * radius
    o = add(bpy.data.objects.new('rock', mesh_obj('rock', bm, mat, True)))
    o.location = loc
    return o

def crystal_mesh(seed, mat, sides=6):
    r = random.Random(seed)
    bm = bmesh.new()
    ang = [i * 2 * math.pi / sides + r.uniform(-.2, .2) for i in range(sides)]
    rad = [r.uniform(.3, .55) for _ in range(sides)]
    z0, z1 = -r.uniform(.5, .8), r.uniform(.5, .8)
    lo = [bm.verts.new((rad[i] * math.cos(a), rad[i] * math.sin(a) * .7, z0 + r.uniform(-.12, .12))) for i, a in enumerate(ang)]
    hi = [bm.verts.new((rad[i] * math.cos(a), rad[i] * math.sin(a) * .7, z1 + r.uniform(-.15, .15))) for i, a in enumerate(ang)]
    bot = bm.verts.new((r.uniform(-.1, .1), 0, z0 - r.uniform(.3, .6)))
    top = bm.verts.new((r.uniform(-.15, .15), 0, z1 + r.uniform(.35, .7)))
    for i in range(sides):
        j = (i + 1) % sides
        bm.faces.new((lo[i], lo[j], hi[j], hi[i])); bm.faces.new((hi[i], hi[j], top)); bm.faces.new((lo[j], lo[i], bot))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj('crystal', bm, mat)

def inst(me, loc, scale, rot):
    o = add(bpy.data.objects.new('i', me)); o.location = loc; o.scale = (scale,) * 3; o.rotation_euler = rot
    return o

def rrot():
    return Euler((R.uniform(0, 6.28), R.uniform(0, 6.28), R.uniform(0, 6.28)))

def beam(a, b, color, strength, radius):
    a, b = Vector(a), Vector(b)
    for rad, st in ((radius, strength), (radius * 4.5, strength * .035)):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=rad, radius2=rad, depth=(b - a).length)
        if rad == radius:
            m = emit('core', color, st)
            t = m.node_tree; tc = t.nodes.new('ShaderNodeTexCoord'); n = t.nodes.new('ShaderNodeTexNoise')
            n.inputs['Scale'].default_value = 2.6; n.inputs['Detail'].default_value = 6
            mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .38; mr.inputs['From Max'].default_value = .68
            mr.inputs['To Min'].default_value = st * .18; mr.inputs['To Max'].default_value = st * 1.5
            geo = t.nodes.new('ShaderNodeNewGeometry')
            t.links.new(geo.outputs['Position'], n.inputs['Vector']); t.links.new(n.outputs['Fac'], mr.inputs['Value'])
            t.links.new(mr.outputs['Result'], t.nodes['Emission'].inputs[1])
        else:
            m = bpy.data.materials.new('halo'); t, new, link = nodes(m)
            e = new('ShaderNodeEmission'); e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = st / rad * .5
            o_ = new('ShaderNodeOutputMaterial'); link(e.outputs[0], o_.inputs['Volume'])
        o = add(bpy.data.objects.new('beam', mesh_obj('beam', bm, m)))
        o.location = (a + b) / 2
        o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()

def light(kind, loc, energy, color, size=1.0, target=(0, 0, 0)):
    l = bpy.data.lights.new('l', kind); l.energy = energy; l.color = color
    if kind == 'AREA': l.size = size
    if kind == 'SUN': l.angle = .02
    o = add(bpy.data.objects.new('l', l)); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

def weather(m, scale, bump, lo, hi, tint, density):
    t = m.node_tree; new, link = t.nodes.new, t.links.new
    b = t.nodes['Principled BSDF']; o = t.nodes['Material Output']
    tc = new('ShaderNodeTexCoord'); n = new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 12
    v = new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = scale * 1.4
    mr = new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .4; mr.inputs['From Max'].default_value = .7
    mr.inputs['To Min'].default_value = lo; mr.inputs['To Max'].default_value = hi
    bp = new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .09
    bp2 = new('ShaderNodeBump'); bp2.inputs['Strength'].default_value = bump * .5; bp2.inputs['Distance'].default_value = .05
    va = new('ShaderNodeVolumeAbsorption'); va.inputs['Color'].default_value = (*tint, 1); va.inputs['Density'].default_value = density
    link(tc.outputs['Object'], n.inputs['Vector']); link(tc.outputs['Object'], v.inputs['Vector'])
    link(n.outputs['Fac'], mr.inputs['Value']); link(mr.outputs['Result'], b.inputs['Roughness'])
    link(v.outputs['Distance'], bp.inputs['Height']); link(n.outputs['Fac'], bp2.inputs['Height'])
    link(bp.outputs['Normal'], bp2.inputs['Normal']); link(bp2.outputs['Normal'], b.inputs['Normal'])
    link(va.outputs[0], o.inputs['Volume'])
    return m

def shell(mat_color, strength, radius, loc):
    m = bpy.data.materials.new('rim'); t, new, link = nodes(m)
    lw = new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5
    pw = new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 5.0
    e = new('ShaderNodeEmission'); e.inputs[0].default_value = (*mat_color, 1)
    mu = new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = strength
    sun = new('ShaderNodeNewGeometry'); dot = new('ShaderNodeVectorMath'); dot.operation = 'DOT_PRODUCT'
    dot.inputs[1].default_value = Vector((.75, .1, .65)).normalized()
    cl = new('ShaderNodeClamp'); mu2 = new('ShaderNodeMath'); mu2.operation = 'MULTIPLY'
    tr = new('ShaderNodeBsdfTransparent'); ad = new('ShaderNodeAddShader'); o = new('ShaderNodeOutputMaterial')
    link(lw.outputs['Facing'], pw.inputs[0]); link(pw.outputs[0], mu.inputs[0])
    link(sun.outputs['Normal'], dot.inputs[0]); link(dot.outputs['Value'], cl.inputs['Value'])
    link(mu.outputs[0], mu2.inputs[0]); link(cl.outputs[0], mu2.inputs[1]); link(mu2.outputs[0], e.inputs[1])
    link(e.outputs[0], ad.inputs[0]); link(tr.outputs[0], ad.inputs[1]); link(ad.outputs[0], o.inputs[0])
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=7, radius=radius)
    add(bpy.data.objects.new('rim', mesh_obj('rim', bm, m, True))).location = loc


def sphere(name, r, mat, loc, sub=4):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    add(bpy.data.objects.new(name, mesh_obj(name, bm, mat, True))).location = loc

# sky: stars and a faint dust cloud
w = bpy.data.worlds.new('w'); sc.world = w
w.use_nodes = True; t = w.node_tree; t.nodes.clear(); new, link = t.nodes.new, t.links.new
tc = new('ShaderNodeTexCoord')
def stars(scale, lo, strength):
    v = new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = scale
    link(tc.outputs['Generated'], v.inputs['Vector'])
    m = new('ShaderNodeMapRange'); m.inputs['From Min'].default_value = lo; m.inputs['From Max'].default_value = 0
    m.inputs['To Max'].default_value = strength
    link(v.outputs['Distance'], m.inputs['Value'])
    return m.outputs['Result']
n = new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 14; n.inputs['Roughness'].default_value = .65
link(tc.outputs['Generated'], n.inputs['Vector'])
ramp = new('ShaderNodeValToRGB')
e = ramp.color_ramp.elements; e[0].position = .46; e[0].color = (.0012, .0017, .004, 1); e[1].position = .78; e[1].color = (.12, .15, .3, 1)
mid = ramp.color_ramp.elements.new(.6); mid.color = (.014, .022, .055, 1)
link(n.outputs['Fac'], ramp.inputs['Fac'])
s1, s2 = stars(420, .06, 2.2), stars(110, .032, 8.0)
a1 = new('ShaderNodeMath'); a1.operation = 'ADD'; link(s1, a1.inputs[0]); link(s2, a1.inputs[1])
a2 = new('ShaderNodeVectorMath'); a2.operation = 'ADD'; link(ramp.outputs['Color'], a2.inputs[0]); link(a1.outputs[0], a2.inputs[1])
bg = new('ShaderNodeBackground'); link(a2.outputs[0], bg.inputs['Color'])
wo = new('ShaderNodeOutputWorld'); link(bg.outputs[0], wo.inputs[0])

cam = bpy.data.cameras.new('c'); cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36
co = add(bpy.data.objects.new('c', cam)); sc.camera = co
def look(pos, target, lens, fstop=None, focus=None):
    co.location = pos; co.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    cam.lens = lens
    if fstop:
        cam.dof.use_dof = True; cam.dof.aperture_fstop = fstop
        cam.dof.focus_distance = (Vector(focus) - Vector(pos)).length

