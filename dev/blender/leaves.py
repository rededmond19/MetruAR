# Ramuri cu frunze modelate în Blender, randate de sus (Cycles) ca plăci RGBA pentru coroane.
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix, Euler
OUT = sys.argv[sys.argv.index('--') + 1]
def half(pts, n=1):  # contur simetric din jumătate: [(x de-a lungul, y semi-lățime)]
    return pts + [(x, -y) for x, y in reversed(pts[1:-1])]
SHAPES = {
 # stejar (gorun): 5-6 lobi rotunjiți pe parte
 'oak': half([(0,0),(.06,.05),(.14,.16),(.2,.09),(.28,.27),(.36,.15),(.46,.36),(.55,.2),(.64,.38),(.72,.2),(.8,.3),(.88,.14),(.95,.16),(1,0)]),
 # fag: oval-eliptic, margine ușor ondulată, vârf ascuțit
 'beech': half([(0,0),(.08,.14),(.2,.27),(.32,.33),(.45,.36),(.58,.33),(.7,.27),(.82,.18),(.92,.08),(1,0)]),
 # mesteacăn: rombic-triunghiular, dublu serat
 'birch': half([(0,0),(.05,.2),(.12,.36),(.2,.42),(.27,.37),(.33,.4),(.41,.32),(.47,.35),(.55,.26),(.61,.28),(.7,.18),(.76,.19),(.86,.09),(1,0)]),
 # salcie albă: lanceolată
 'willow': half([(0,0),(.1,.05),(.3,.085),(.5,.09),(.7,.07),(.88,.035),(1,0)]),
}
CFG = {  # lungime frunză (în unități de placă), pețiol, nr. frunze, culori (fața / variație), distanța între frunze
 'oak':    dict(L=.13, pet=.012, n=170, col=(.075,.17,.035), var=.35, twigs=9),
 'beech':  dict(L=.115, pet=.012, n=180, col=(.085,.21,.04), var=.3, twigs=9),
 'birch':  dict(L=.075,  pet=.03,  n=230, col=(.1,.22,.045), var=.3, twigs=11),
 'willow': dict(L=.15,  pet=.008, n=220, col=(.15,.23,.11), var=.25, twigs=11),
}
def mat(name, col, rough=.55, trans=.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    return m
def leaf_mesh(kind, L, col, rnd):
    bm = bmesh.new(); vs = [bm.verts.new((x * L, y * L, 0)) for x, y in SHAPES[kind]]
    bm.faces.new(vs); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    for v in bm.verts:  # nervura mediană ridicată, margini lăsate; vârf curbat
        v.co.z = -abs(v.co.y) * .35 - (v.co.x / L) ** 2 * L * .12
    me = bpy.data.meshes.new('leaf'); bm.to_mesh(me); bm.free()
    k = 1 + rnd.uniform(-1, 1) * CFG[kind]['var']
    c = (col[0] * k * rnd.uniform(.9, 1.15), col[1] * k, col[2] * k * rnd.uniform(.8, 1.1))
    me.materials.append(mat('l', c, .5)); return me
def twig(points, r0, col=(.09, .06, .04)):
    cu = bpy.data.curves.new('tw', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 1
    sp = cu.splines.new('POLY'); sp.points.add(len(points) - 1)
    for i, (p, q) in enumerate(zip(sp.points, points)):
        p.co = (*q, 1); p.radius = r0 * (1 - .8 * i / (len(points) - 1))
    ob = bpy.data.objects.new('tw', cu); cu.materials.append(mat('tw', col, .8)); bpy.context.collection.objects.link(ob); return ob
def build_broadleaf(kind):
    rnd = random.Random(hash(kind) % 1000 + 3); c = CFG[kind]; L = c['L']
    # ramura pornește din mijlocul laturii de jos (0,-.5) și se desface în evantai
    axes = []
    main = [(0, -.5 + t * .92, 0) for t in (0, .25, .5, .75, 1)]
    main = [(x + math.sin(i * 1.3) * .02, y, 0) for i, (x, y, z) in enumerate(main)]
    axes.append(main); twig(main, .012)
    for k in range(c['twigs']):
        t0 = .12 + .7 * k / c['twigs']; side = -1 if k % 2 else 1
        base = Vector((main[0][0], -.5 + t0 * .92, 0)); ang = math.radians(90 - side * rnd.uniform(40, 78))
        ln = rnd.uniform(.4, .58) * (1.08 - .55 * t0)
        pts = [tuple(base + Vector((math.cos(ang), math.sin(ang), 0)) * ln * u + Vector((0, 0, 0))) for u in (0, .33, .66, 1)]
        if kind in ('birch', 'willow'):  # ramuri pendule: vârful se lasă
            pts = [(x, y - (i / 3) ** 2 * .1, z) for i, (x, y, z) in enumerate(pts)]
        axes.append(pts); twig(pts, .007)
        mid = Vector(pts[2]); a2 = ang + side * rnd.uniform(-.9, .9); l2 = ln * .5
        sub = [tuple(mid + Vector((math.cos(a2), math.sin(a2), 0)) * l2 * u) for u in (0, .5, 1)]
        axes.append(sub); twig(sub, .005)
    n = c['n']; per = n // len(axes)
    for ax in axes:
        for j in range(per):
            u = .12 + .88 * (j + rnd.random()) / per; f = u * (len(ax) - 1); a = min(len(ax) - 2, int(f)); w = f - a
            p = Vector(ax[a]).lerp(Vector(ax[a + 1]), w); d = (Vector(ax[a + 1]) - Vector(ax[a])).normalized()
            base_ang = math.atan2(d.y, d.x); side = 1 if j % 2 else -1
            ang = base_ang + side * rnd.uniform(.5, 1.15)
            me = leaf_mesh(kind, L * rnd.uniform(.75, 1.15), c['col'], rnd)
            ob = bpy.data.objects.new('lf', me); bpy.context.collection.objects.link(ob)
            pet = c['pet']
            ob.location = (p.x + math.cos(ang) * pet, p.y + math.sin(ang) * pet, rnd.uniform(.0, .03))
            ob.rotation_euler = Euler((rnd.uniform(-.5, .5), rnd.uniform(-.35, .2), ang), 'XYZ')
            if kind in ('willow', 'birch'): ob.rotation_euler = Euler((rnd.uniform(-.6, .6), rnd.uniform(-.3, .3), ang * .5 + (-math.pi / 2) * .5 if kind == 'willow' else ang), 'XYZ')
def build_spruce():
    rnd = random.Random(5)
    # cetină: ax orizontal (de la stânga la dreapta, ca în placa veche), rămurele laterale, ace dese
    axes = [[(-.5 + .98 * t, .0 + math.sin(t * 3.1) * .03 - t * t * .05, 0) for t in (0, .2, .4, .6, .8, 1)]]
    twig(axes[0], .014, (.12, .08, .05))
    for k in range(18):
        t0 = .05 + .86 * k / 18; side = -1 if k % 2 else 1
        bx = -.5 + .98 * t0; by = math.sin(t0 * 3.1) * .03 - t0 * t0 * .05
        ang = side * math.radians(rnd.uniform(42, 66)); ln = rnd.uniform(.3, .46) * (1.12 - .62 * t0)
        pts = [(bx + math.cos(ang) * ln * u, by + math.sin(ang) * ln * u, -u * .03) for u in (0, .5, 1)]
        axes.append(pts); twig(pts, .007, (.12, .08, .05))
    bm = bmesh.new()
    for ax in axes:
        seglen = sum((Vector(ax[i + 1]) - Vector(ax[i])).length for i in range(len(ax) - 1)); nn = int(seglen * 420)
        for j in range(nn):
            u = (j + rnd.random()) / nn; f = u * (len(ax) - 1); a = min(len(ax) - 2, int(f)); w = f - a
            p = Vector(ax[a]).lerp(Vector(ax[a + 1]), w); d = (Vector(ax[a + 1]) - Vector(ax[a])).normalized()
            ang = math.atan2(d.y, d.x) + (1 if j % 2 else -1) * rnd.uniform(.55, 1.2); ln = rnd.uniform(.045, .07); wd = .0065
            dx, dy = math.cos(ang), math.sin(ang); nx, ny = -dy * wd, dx * wd; z = rnd.uniform(0, .02)
            vs = [bm.verts.new((p.x - nx, p.y - ny, z)), bm.verts.new((p.x + nx, p.y + ny, z)), bm.verts.new((p.x + dx * ln, p.y + dy * ln, z + rnd.uniform(-.006, .01)))]
            bm.faces.new(vs)
    me = bpy.data.meshes.new('needles'); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new('needles', me); bpy.context.collection.objects.link(ob)
    m = bpy.data.materials.new('nd'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    oi = nt.nodes.new('ShaderNodeObjectInfo'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 60
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (.018, .06, .028, 1); ramp.color_ramp.elements[1].color = (.05, .14, .055, 1)
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .5
    me.materials.append(m)
def render(kind, size=512):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 40; sc.cycles.use_denoising = False
    sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = size; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'; sc.render.threads_mode = 'AUTO'
    if kind == 'spruce': build_spruce()
    else: build_broadleaf(kind)
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = 1.04; co = bpy.data.objects.new('c', cam); co.location = (0, 0, 2); sc.collection.objects.link(co); sc.camera = co
    sun = bpy.data.lights.new('s', 'SUN'); sun.energy = 2.3; sun.angle = .3; so = bpy.data.objects.new('s', sun); so.rotation_euler = (math.radians(38), 0, math.radians(30)); sc.collection.objects.link(so)
    w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.75, .85, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55; sc.world = w
    sc.render.filepath = f'{OUT}/leaf_{kind}.png'; bpy.ops.render.render(write_still=True)
for k in ('oak', 'beech', 'birch', 'willow', 'spruce'):
    render(k); print('rendered', k)
