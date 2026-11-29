# Copaci modelați în Blender (bpy), specie cu specie, din schelete desenate de mână.
# Unități: metri de joc; Blender Z = sus. Export: mdl/trees.json (lemn: pos/nor/uv/idx; frunziș: ancore pentru plăcile cu frunze)
import bpy, bmesh, json, math, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)

def limb_curve(name, limbs, sides_res=1):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = 1.0; cu.bevel_resolution = sides_res; cu.resolution_u = 2; cu.use_fill_caps = True
    for pts in limbs:
        sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1)
        for p, (x, y, z, r) in zip(sp.points, pts):
            p.co = (x, y, z, 1.0); p.radius = r
        sp.use_endpoint_u = True; sp.order_u = min(3, len(pts))
    ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob)
    return ob

def to_mesh(ob, max_tris):
    bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    bpy.ops.object.convert(target='MESH')
    me = ob.data
    tris = sum(len(p.vertices) - 2 for p in me.polygons)
    if tris > max_tris:
        m = ob.modifiers.new('dec', 'DECIMATE'); m.ratio = max_tris / tris
        bpy.ops.object.modifier_apply(modifier='dec')
    bpy.ops.object.shade_smooth()
    return ob

def export_mesh(ob, vscale=0.35):
    me = ob.data; me.calc_loop_triangles()
    uvl = me.uv_layers.active.data if me.uv_layers.active else None
    pos, nor, uv, idx, cache = [], [], [], [], {}
    for t in me.loop_triangles:
        for li in t.loops:
            l = me.loops[li]; v = me.vertices[l.vertex_index]
            u = uvl[li].uv if uvl else (0, 0)
            n = l.normal if hasattr(l, 'normal') else v.normal
            key = (l.vertex_index, round(u[0], 3), round(u[1], 3))
            if key not in cache:
                cache[key] = len(pos) // 3
                # Blender (x,y,z) -> joc (x, z, -y)
                pos += [round(v.co.x, 3), round(v.co.z, 3), round(-v.co.y, 3)]
                nor += [round(n.x, 2), round(n.z, 2), round(-n.y, 2)]
                # u = de-a lungul ramurii (0..1), v = în jur; lemnul are scoarța de-a lungul trunchiului
                uv += [round(u[0] * 2.0, 3), round(u[1] * 3.0, 3)]
            idx.append(cache[key])
    return dict(p=pos, n=nor, uv=uv, i=idx)

def anchors_along(limbs, which, per, size, spread, droop=0.0, seed=1):
    """ancore pentru plăcile de frunze: de-a lungul jumătății exterioare a ramurilor terminale"""
    import random; rnd = random.Random(seed); out = []
    for li in which:
        pts = [Vector(p[:3]) for p in limbs[li]]
        n = len(pts)
        for k in range(per):
            t = 0.45 + 0.55 * (k + rnd.random() * .6) / per
            f = t * (n - 1); a = min(n - 2, int(f)); u = f - a
            p = pts[a].lerp(pts[a + 1], u)
            d = (pts[a + 1] - pts[a]).normalized()
            off = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-.5, 1))) * spread
            p = p + off; p.z -= droop * rnd.random()
            yaw = math.atan2(d.y, d.x) + rnd.uniform(-.9, .9)
            out.append([round(p.x, 2), round(p.z, 2), round(-p.y, 2), round(yaw, 2), round(rnd.uniform(-.9, .9), 2), round(size * rnd.uniform(.8, 1.25), 2)])
    return out

def roots(r, n=4, seed=0, ln=1.0):
    import random; rnd = random.Random(seed); out = []
    for k in range(n):
        an = k / n * math.tau + rnd.uniform(-.4, .4); dx, dy = math.cos(an), math.sin(an); l = ln * rnd.uniform(.8, 1.2)
        out.append([(dx*r*.3, dy*r*.3, .7, r*.55), (dx*r*1.3*l, dy*r*1.3*l, .12, r*.42), (dx*r*2.4*l, dy*r*2.4*l, -.35, r*.18)])
    return out

TREES = {}

# ---------------- STEJAR (Quercus petraea / robur): trunchi scurt și gros, șarpante grele, coroană largă ----------------
def oak(v):
    m = 1 if v == 0 else -1
    L = [
     [(0,0,-.4,.62),(0.02,0,.6,.5),(0.06*m,.03,1.9,.42),(0.1*m,.05,3.0,.38),(0.05*m,.1,3.9,.3)],                       # 0 trunchi
     [(0.1*m,.05,2.9,.3),(1.0*m,.3,3.7,.24),(2.1*m,.5,4.4,.17),(3.1*m,.9,5.2,.1),(3.7*m,1.3,6.0,.05)],                   # 1 șarpantă est
     [(0.08*m,.05,3.2,.28),(-.8*m,.7,4.0,.22),(-1.9*m,1.2,4.9,.15),(-2.9*m,1.4,5.6,.09),(-3.5*m,1.8,6.3,.05)],           # 2 șarpantă vest
     [(0.05*m,.1,3.6,.26),(.2*m,-.9,4.5,.2),(.6*m,-1.9,5.4,.14),(.8*m,-2.8,6.3,.08),(1.2*m,-3.3,7.0,.04)],               # 3 șarpantă sud
     [(0.05*m,.1,3.9,.28),(-.1*m,.2,5.0,.2),(.2*m,.1,6.2,.14),(.1*m,-.2,7.4,.08),(.3*m,0,8.3,.04)],                      # 4 ax central
     [(0.06*m,.08,3.4,.2),(-.5*m,-.8,4.3,.15),(-1.5*m,-1.6,5.0,.1),(-2.4*m,-2.2,5.9,.05)],                               # 5 sud-vest
     [(2.1*m,.5,4.4,.1),(2.4*m,-.5,5.2,.07),(2.9*m,-1.2,6.0,.04)],                                                        # 6 ramură din 1
     [(2.1*m,.5,4.4,.1),(2.0*m,1.4,5.3,.07),(2.3*m,2.2,6.1,.04)],                                                         # 7
     [(-1.9*m,1.2,4.9,.1),(-1.7*m,2.1,5.8,.07),(-1.2*m,2.9,6.6,.04)],                                                     # 8 din 2
     [(-1.9*m,1.2,4.9,.09),(-2.6*m,.3,5.9,.06),(-3.0*m,-.4,6.7,.03)],                                                     # 9
     [(.6*m,-1.9,5.4,.09),(1.6*m,-2.0,6.2,.06),(2.3*m,-2.4,6.9,.03)],                                                     # 10 din 3
     [(.2*m,.1,6.2,.09),(1.0*m,.8,7.0,.06),(1.6*m,1.3,7.8,.03)],                                                          # 11 din 4
     [(.2*m,.1,6.2,.09),(-.8*m,-.4,7.1,.06),(-1.5*m,-.6,7.9,.03)],                                                        # 12
     [(-.1*m,.2,5.0,.1),(-.6*m,1.1,5.9,.07),(-.4*m,1.9,6.9,.04)],                                                         # 13
    ]
    A = anchors_along(L, [1,2,3,4,5], 5, 2.2, .55, .2, 11+v) + anchors_along(L, [6,7,8,9,10,11,12,13], 4, 2.0, .5, .2, 21+v)
    L += roots(.62, 5, 3+v, 1.0)
    return L, A, 'oak', 'bark', 400

# ---------------- FAG (Fagus sylvatica): trunchi drept, înalt, neted; ramuri ascendente, coroană ovoidă ----------------
def beech(v):
    m = 1 if v == 0 else -1
    L = [
     [(0,0,-.4,.46),(0,0,1.2,.38),(.03*m,0,3.2,.33),(.05*m,.02,5.2,.27),(.02*m,0,7.0,.19),(.06*m,.03,8.8,.1),(.02*m,0,10.4,.04)],  # 0 trunchi
     [(.04*m,.01,4.4,.16),(.9*m,.4,5.3,.12),(1.7*m,.8,6.4,.08),(2.3*m,1.0,7.6,.04)],
     [(.04*m,.01,4.9,.16),(-.8*m,.5,5.8,.12),(-1.6*m,.7,6.9,.08),(-2.2*m,.8,8.0,.04)],
     [(.04*m,.01,5.4,.15),(.3*m,-.9,6.2,.11),(.5*m,-1.7,7.3,.07),(.6*m,-2.2,8.4,.03)],
     [(.03*m,0,5.9,.14),(-.4*m,-.8,6.8,.1),(-1.0*m,-1.5,7.8,.06),(-1.3*m,-1.9,8.8,.03)],
     [(.03*m,0,6.5,.13),(.7*m,.6,7.3,.09),(1.2*m,1.2,8.3,.05),(1.4*m,1.5,9.2,.03)],
     [(.03*m,0,7.0,.12),(-.6*m,.3,7.9,.08),(-1.1*m,.4,8.9,.05),(-1.3*m,.5,9.7,.03)],
     [(.04*m,.02,7.8,.1),(.5*m,-.5,8.6,.07),(.8*m,-.8,9.5,.04)],
     [(.05*m,.03,8.4,.09),(-.3*m,.6,9.2,.06),(-.4*m,.9,10.0,.03)],
     [(.9*m,.4,5.3,.07),(1.5*m,-.3,5.9,.05),(2.1*m,-.7,6.6,.03)],
     [(-.8*m,.5,5.8,.07),(-1.2*m,1.3,6.3,.05),(-1.5*m,2.0,7.0,.03)],
    ]
    A = anchors_along(L, [1,2,3,4,5,6,7,8], 6, 2.0, .5, .25, 31+v) + anchors_along(L, [9,10], 4, 1.9, .4, .2, 41+v) + anchors_along(L, [0], 4, 1.9, .5, 0, 51+v)[-3:]
    L += roots(.46, 4, 5+v, .9)
    return L, A, 'beech', 'beech', 350

# ---------------- MESTEACĂN (Betula pendula): trunchi subțire, ușor aplecat, ramuri fine cu vârfuri pendule ----------------
def birch(v):
    m = 1 if v == 0 else -1
    L = [
     [(0,0,-.4,.25),(.05*m,0,1.5,.2),(.18*m,.05,3.5,.17),(.3*m,.05,5.5,.13),(.34*m,.1,7.2,.08),(.3*m,.1,8.6,.04),(.34*m,.12,9.6,.02)],
     [(.2*m,.05,3.9,.07),(.9*m,.2,4.8,.05),(1.5*m,.3,5.3,.03),(1.9*m,.35,4.9,.02)],
     [(.25*m,.05,4.6,.07),(-.5*m,.4,5.5,.05),(-1.1*m,.7,6.0,.03),(-1.5*m,.9,5.5,.02)],
     [(.28*m,.05,5.2,.06),(.5*m,-.6,6.1,.045),(.7*m,-1.2,6.6,.03),(.8*m,-1.6,6.1,.02)],
     [(.3*m,.06,5.9,.06),(-.2*m,-.6,6.8,.04),(-.6*m,-1.1,7.2,.03),(-.8*m,-1.4,6.7,.02)],
     [(.32*m,.08,6.5,.055),(.9*m,.5,7.3,.04),(1.3*m,.9,7.6,.025),(1.5*m,1.1,7.1,.02)],
     [(.34*m,.1,7.1,.05),(-.2*m,.6,7.9,.035),(-.5*m,1.0,8.2,.025),(-.6*m,1.2,7.7,.02)],
     [(.32*m,.1,7.8,.045),(.7*m,-.2,8.5,.03),(1.0*m,-.4,8.7,.02),(1.1*m,-.5,8.2,.015)],
     [(.3*m,.1,8.4,.04),(0*m,.3,9.1,.025),(-.2*m,.5,9.2,.02)],
    ]
    L = [L[0]] + [[(b[0][0] + (x - b[0][0]) * 1.45, b[0][1] + (y - b[0][1]) * 1.45, z, r) for (x, y, z, r) in b] for b in L[1:]]
    A = anchors_along(L, [1,2,3,4,5,6,7,8], 6, 2.15, .45, .9, 61+v) + anchors_along(L, [0], 6, 1.9, .4, .4, 71+v)[-4:]
    return L, A, 'birch', 'birch', 220

# ---------------- MOLID (Picea abies): ax drept, verticile de ramuri lăsate în jos cu vârful ridicat ----------------
def spruce(v):
    import random; rnd = random.Random(7 + v)
    H = 14.0 if v == 0 else 12.2
    L = [[(0,0,-.4,.34),(0,0,2.0,.27),(.02,0,5.0,.2),(0,.02,8.5,.12),(0,0,11.5,.05),(0,0,H,.015)]]
    A = []
    nw = 11 if v == 0 else 10
    for w in range(nw):
        t = w / (nw - 1); z = H * (.2 + .76 * t); ln = (3.9 * (1 - t) ** .85 + .55) * (1.0 if v == 0 else .92)
        nb = 5 if w < nw - 2 else 4
        for b in range(nb):
            an = b / nb * math.tau + w * 0.9 + rnd.uniform(-.25, .25)
            l2 = ln * rnd.uniform(.82, 1.12); dr = l2 * (.26 - .16 * t)
            cx, cy = math.cos(an), math.sin(an)
            if w < 4 and b % 2 == 0:   # ramurile joase se văd: le modelăm și ca lemn
                L.append([(cx*.15, cy*.15, z, .05), (cx*l2*.45, cy*l2*.45, z - dr*.7, .035), (cx*l2*.9, cy*l2*.9, z - dr, .015)])
            # placa de cetină: centrată la jumătatea ramurii; [x,y,z, unghi, cădere, lungime]
            A.append([round(cx*l2*.47, 2), round(z - dr*.55, 2), round(-cy*l2*.47, 2), round(an, 2), round(.32 - .2*t, 2), round(l2*1.08, 2)])
    A.append([0, round(H - .5, 2), 0, 0, -1.2, 1.3])
    L += roots(.34, 4, 9+v, .8)
    return L, A, 'spruce', 'bark', 240

# ---------------- SALCIE ALBĂ (Salix alba): trunchi scurt și gros, șarpante arcuite, vârfuri lăsate spre apă ----------------
def willow(v):
    m = 1 if v == 0 else -1
    L = [
     [(0,0,-.4,.55),(.05*m,0,.8,.46),(.12*m,.04,1.7,.4),(.15*m,.05,2.4,.36)],
     [(.15*m,.05,2.3,.26),(1.0*m,.2,3.4,.2),(2.0*m,.4,4.6,.13),(3.0*m,.6,5.2,.07),(3.9*m,.8,4.7,.03)],
     [(.15*m,.05,2.3,.25),(-.7*m,.6,3.5,.19),(-1.7*m,1.2,4.7,.12),(-2.7*m,1.7,5.2,.06),(-3.5*m,2.1,4.6,.03)],
     [(.15*m,.05,2.4,.24),(.3*m,-.8,3.6,.18),(.7*m,-1.8,4.8,.11),(1.0*m,-2.8,5.3,.06),(1.3*m,-3.6,4.7,.03)],
     [(.15*m,.05,2.4,.25),(.1*m,.1,3.8,.18),(-.1*m,0,5.2,.12),(.1*m,.2,6.4,.07),(0,.3,7.2,.03)],
     [(.15*m,.05,2.3,.2),(-.8*m,-.7,3.4,.15),(-1.8*m,-1.5,4.5,.09),(-2.6*m,-2.2,4.9,.05),(-3.2*m,-2.7,4.3,.03)],
     [(2.0*m,.4,4.6,.07),(2.3*m,1.3,5.2,.05),(2.7*m,2.0,4.8,.03)],
     [(-1.7*m,1.2,4.7,.07),(-1.3*m,2.2,5.4,.05),(-1.1*m,3.0,5.0,.03)],
     [(-.1*m,0,5.2,.07),(.9*m,-.6,6.0,.05),(1.6*m,-1.0,5.7,.03)],
     [(-.1*m,0,5.2,.07),(-.9*m,.7,6.1,.05),(-1.6*m,1.1,5.8,.03)],
    ]
    A = anchors_along(L, [1,2,3,4,5], 6, 2.1, .45, .9, 81+v) + anchors_along(L, [6,7,8,9], 4, 1.9, .4, .8, 91+v)
    L += roots(.55, 4, 13+v, 1.0)
    return L, A, 'willow', 'bark', 360

# ---------------- ARBUST (alun / păducel): mai multe tulpini din aceeași tulpină-mamă ----------------
def shrub(v):
    import random; rnd = random.Random(40 + v); L = []
    n = 6 if v == 0 else 5; H = 2.3 if v == 0 else 1.8
    for k in range(n):
        an = k / n * math.tau + rnd.uniform(-.3, .3); dx, dy = math.cos(an), math.sin(an); sp = rnd.uniform(.7, 1.25); h = H * rnd.uniform(.75, 1.1)
        L.append([(dx*.08, dy*.08, -.2, .06), (dx*.3*sp, dy*.3*sp, h*.4, .05), (dx*.75*sp, dy*.75*sp, h*.75, .035), (dx*1.15*sp, dy*1.15*sp, h, .015)])
    A = anchors_along(L, list(range(n)), 3, 1.35, .25, .15, 45 + v)
    return L, A, ('beech' if v == 0 else 'birch'), 'bark', 100

# ---------------- COPAC USCAT: trunchi rupt, câteva cioturi ----------------
def snag(v):
    m = 1 if v == 0 else -1
    L = [
     [(0,0,-.4,.4),(.03*m,0,1.5,.33),(.08*m,.03,3.4,.27),(.05*m,.05,5.2,.2),(.12*m,.02,6.4,.13),(.2*m,0,6.9,.09)],
     [(.07*m,.03,3.6,.12),(.8*m,.3,4.3,.08),(1.5*m,.5,4.6,.04)],
     [(.05*m,.05,4.8,.11),(-.6*m,.5,5.6,.07),(-1.0*m,.9,6.5,.03)],
     [(.06*m,.04,2.6,.09),(.2*m,-.7,3.0,.05),(.3*m,-1.1,3.1,.03)],
    ]
    if v == 1: L[0] = L[0][:4] + [(.1*m,.05,5.6,.17)]
    L += roots(.4, 4, 17 + v, .9)
    return L, [], 'oak', 'bark', 190

# ---------------- TRUNCHI CĂZUT ----------------
def log(v):
    L = [[(-2.6,0,.28,.3),(-1.2,.05,.27,.28),(.4,.08,.25,.25),(1.8,.05,.22,.2),(2.7,0,.2,.16)],
         [(.4,.08,.3,.09),(.6,.5,.8,.06),(.7,.8,1.2,.03)],
         [(-1.2,.05,.3,.08),(-1.3,-.5,.7,.05)]]
    return L, [], 'oak', 'bark', 70

for name, fn in (('oak', oak), ('beech', beech), ('birch', birch), ('spruce', spruce), ('willow', willow), ('shrub', shrub), ('snag', snag), ('log', log)):
    for v in ((0,) if name == 'log' else (0, 1)):
        L, A, leaf, bark, budget = fn(v)
        ob = limb_curve(f'{name}{v}', L, 1)
        ob = to_mesh(ob, budget)
        d = export_mesh(ob)
        d.update(a=A, leaf=leaf, bark=bark)
        TREES[f'{name}{v}'] = d
        print(name, v, 'tris', len(d['i']) // 3, 'verts', len(d['p']) // 3, 'cards', len(A))

out = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'trees.json'
json.dump(TREES, open(out, 'w'), separators=(',', ':'))
bpy.ops.wm.save_as_mainfile(filepath=out.replace('.json', '.blend'))
bpy.ops.export_scene.gltf(filepath=out.replace('.json', '.glb'), export_format='GLB')

# ---------------- STÂNCI: aflorimente modelate (icosferă deformată cu zgomot, turtită, colțuroasă) ----------------
def rock(v):
    import random; from mathutils import noise
    rnd = random.Random(70 + v)
    me = bpy.data.meshes.new(f'rock{v}'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
    sx, sy, sz = [(1.3, 1.0, .7), (1.0, 1.15, 1.0), (1.6, .9, .55)][v]
    off = Vector((v * 7.3, v * 3.1, v * 5.7))
    for vt in bm.verts:
        p = vt.co.copy(); n1 = noise.noise(p * 1.1 + off); n2 = noise.noise(p * 2.6 + off * 2); 
        d = 1 + .38 * n1 + .16 * n2
        # fațete: trepte pe verticală, ca la stânca stratificată
        p = p * d; p.z = round(p.z * 3.2) / 3.2 * .75 + p.z * .25
        vt.co = Vector((p.x * sx, p.y * sy, max(p.z * sz, -.25)))
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(f'rock{v}', me); bpy.context.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    m = ob.modifiers.new('dec', 'DECIMATE'); m.ratio = .5; bpy.ops.object.modifier_apply(modifier='dec')
    bpy.ops.object.shade_flat() if v == 1 else bpy.ops.object.shade_smooth()
    me = ob.data; me.calc_loop_triangles(); pos, nor, uv, idx = [], [], [], []
    for t in me.loop_triangles:
        for li in t.loops:
            l = me.loops[li]; c = me.vertices[l.vertex_index].co; n = t.normal if v == 1 else me.vertices[l.vertex_index].normal
            idx.append(len(pos) // 3)
            pos += [round(c.x, 3), round(c.z, 3), round(-c.y, 3)]; nor += [round(n.x, 2), round(n.z, 2), round(-n.y, 2)]
            uv += [round(c.x * .45 + c.y * .2, 3), round(c.z * .55 + c.y * .2, 3)]
    ob.select_set(False)
    return dict(p=pos, n=nor, uv=uv, i=idx, a=[], leaf='oak', bark='rock')
for v in (0, 1, 2):
    TREES[f'rock{v}'] = rock(v); print('rock', v, 'tris', len(TREES[f'rock{v}']['i']) // 3)
json.dump(TREES, open(out, 'w'), separators=(',', ':'))
bpy.ops.wm.save_as_mainfile(filepath=out.replace('.json', '.blend'))
