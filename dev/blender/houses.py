# Case modelate în Blender: 3 tipuri x 2 variante. Lot 10x10 (x, y=adâncime, z=sus); fațada spre +y.
import bpy, bmesh, json, math, sys, random
from mathutils import Vector, noise
bpy.ops.wm.read_factory_settings(use_empty=True)
class Model:
    def __init__(s): s.bm = {}; 
    def get(s, mat):
        if mat not in s.bm: b = bmesh.new(); b.loops.layers.uv.new('uv'); s.bm[mat] = b
        return s.bm[mat]
    def quad(s, mat, pts, uvs=None):
        b = s.get(mat); vs = [b.verts.new(p) for p in pts]; f = b.faces.new(vs); f.normal_update(); n = f.normal; uvl = b.loops.layers.uv['uv']
        for l, p in zip(f.loops, pts):
            if uvs: l[uvl].uv = uvs[list(pts).index(p)]
            else:
                ax, ay, az = abs(n.x), abs(n.y), abs(n.z)
                l[uvl].uv = (p[0], p[1]) if az >= ax and az >= ay else ((p[1], p[2]) if ax >= ay else (p[0], p[2]))
        return f
    def box(s, mat, x0, y0, x1, y1, z0, z1, skip=''):
        P = lambda x, y, z: (x, y, z)
        if 'b' not in skip: s.quad(mat, [P(x0,y0,z0), P(x0,y1,z0), P(x1,y1,z0), P(x1,y0,z0)])
        if 't' not in skip: s.quad(mat, [P(x0,y0,z1), P(x1,y0,z1), P(x1,y1,z1), P(x0,y1,z1)])
        s.quad(mat, [P(x0,y0,z0), P(x1,y0,z0), P(x1,y0,z1), P(x0,y0,z1)])
        s.quad(mat, [P(x1,y1,z0), P(x0,y1,z0), P(x0,y1,z1), P(x1,y1,z1)])
        s.quad(mat, [P(x0,y1,z0), P(x0,y0,z0), P(x0,y0,z1), P(x0,y1,z1)])
        s.quad(mat, [P(x1,y0,z0), P(x1,y1,z0), P(x1,y1,z1), P(x1,y0,z1)])
    def post(s, mat, x, y, z0, z1, r=.09, n=6):
        for k in range(n):
            a0, a1 = k / n * math.tau, (k + 1) / n * math.tau
            p = [(x + math.cos(a0)*r, y + math.sin(a0)*r, z0), (x + math.cos(a1)*r, y + math.sin(a1)*r, z0), (x + math.cos(a1)*r, y + math.sin(a1)*r, z1), (x + math.cos(a0)*r, y + math.sin(a0)*r, z1)]
            s.quad(mat, p, [(a0*r*3, z0), (a1*r*3, z0), (a1*r*3, z1), (a0*r*3, z1)])
    def log(s, mat, x0, y0, x1, y1, z, r=.12, n=6):
        d = Vector((x1-x0, y1-y0, 0)); L = d.length; d.normalize(); side = Vector((-d.y, d.x, 0))
        for k in range(n):
            a0, a1 = k / n * math.tau, (k + 1) / n * math.tau
            o0 = side * math.cos(a0) * r + Vector((0, 0, math.sin(a0) * r)); o1 = side * math.cos(a1) * r + Vector((0, 0, math.sin(a1) * r))
            A = Vector((x0, y0, z)); B = Vector((x1, y1, z))
            s.quad(mat, [tuple(A+o0), tuple(B+o0), tuple(B+o1), tuple(A+o1)], [(0, a0*r*3), (L, a0*r*3), (L, a1*r*3), (0, a1*r*3)])
    def slope(s, mat, a, b, c, d, th=.2, nx=1, ny=1, wob=0.0, seed=0):
        """pantă de acoperiș: a,b pe streașină (stânga, dreapta), c,d pe coamă; uv: u de-a lungul streșinii, v pe pantă"""
        a, b, c, d = map(Vector, (a, b, c, d)); L = (b - a).length; S = (c - b).length
        nrm = (b - a).cross(d - a).normalized()
        if nrm.z < 0: nrm = -nrm
        def P(u, v):
            p = a.lerp(b, u).lerp(d.lerp(c, u), v)
            if wob: p = p + nrm * wob * (noise.noise(Vector((p.x * .9 + seed, p.y * .9, p.z * .9))) + .35 * math.sin(v * 3.1))
            return p
        for i in range(nx):
            for j in range(ny):
                u0, u1, v0, v1 = i / nx, (i + 1) / nx, j / ny, (j + 1) / ny
                q = [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]
                f = s.quad(mat, [tuple(x) for x in q], [(u0*L, v0*S), (u1*L, v0*S), (u1*L, v1*S), (u0*L, v1*S)])
                if f.normal.z < 0: f.normal_flip()
                qb = [x - nrm * th for x in q]
                f2 = s.quad(mat, [tuple(x) for x in reversed(qb)], [(u0*L, v1*S), (u1*L, v1*S), (u1*L, v0*S), (u0*L, v0*S)])
                if f2.normal.z > 0: f2.normal_flip()
        # margini (grosimea)
        for (p0, p1) in ((P(0,0), P(1,0)), (P(1,0), P(1,1)), (P(1,1), P(0,1)), (P(0,1), P(0,0))):
            s.quad(mat, [tuple(p0), tuple(p1), tuple(p1 - nrm*th), tuple(p0 - nrm*th)], [(0,0), ((p1-p0).length,0), ((p1-p0).length,th), (0,th)])
    def gable(s, mat, x0, y0, x1, y1, z, rise, ov=.5, axis='x', th=.2, end=None, n=(1,1), wob=0, seed=0):
        if axis == 'x':
            yc = (y0 + y1) / 2; hw = (y1 - y0) / 2 + ov; k = rise / ((y1 - y0) / 2); ze = z - ov * k; zr = z + rise
            s.slope(mat, (x0-ov, y1+ov, ze), (x1+ov, y1+ov, ze), (x1+ov, yc, zr), (x0-ov, yc, zr), th, n[0], n[1], wob, seed)
            s.slope(mat, (x1+ov, y0-ov, ze), (x0-ov, y0-ov, ze), (x0-ov, yc, zr), (x1+ov, yc, zr), th, n[0], n[1], wob, seed+5)
            if end:
                for xx, flip in ((x0, 1), (x1, 0)):
                    pts = [(xx, y0, z), (xx, y1, z), (xx, yc, zr - th)]
                    b = s.get(end); vs = [b.verts.new(p) for p in (pts if flip else pts[::-1])]; f = b.faces.new(vs); uvl = b.loops.layers.uv['uv']
                    for l in f.loops: l[uvl].uv = (l.vert.co.y, l.vert.co.z)
        else:
            xc = (x0 + x1) / 2; k = rise / ((x1 - x0) / 2); ze = z - ov * k; zr = z + rise
            s.slope(mat, (x1+ov, y1+ov, ze), (x1+ov, y0-ov, ze), (xc, y0-ov, zr), (xc, y1+ov, zr), th, n[0], n[1], wob, seed)
            s.slope(mat, (x0-ov, y0-ov, ze), (x0-ov, y1+ov, ze), (xc, y1+ov, zr), (xc, y0-ov, zr), th, n[0], n[1], wob, seed+5)
            if end:
                for yy, flip in ((y0, 0), (y1, 1)):
                    pts = [(x0, yy, z), (x1, yy, z), (xc, yy, zr - th)]
                    b = s.get(end); vs = [b.verts.new(p) for p in (pts if flip else pts[::-1])]; f = b.faces.new(vs); uvl = b.loops.layers.uv['uv']
                    for l in f.loops: l[uvl].uv = (l.vert.co.x, l.vert.co.z)
    def hip(s, mat, x0, y0, x1, y1, z, rise, ov=.45, th=.2):
        X0, Y0, X1, Y1 = x0-ov, y0-ov, x1+ov, y1+ov; w = min(X1-X0, Y1-Y0) / 2; zr = z + rise; ze = z - ov * rise / (w - ov)
        if (X1 - X0) >= (Y1 - Y0):
            yc = (Y0+Y1)/2; ra, rb = (X0 + w, yc, zr), (X1 - w, yc, zr)
            s.slope(mat, (X0,Y1,ze), (X1,Y1,ze), rb, ra, th); s.slope(mat, (X1,Y0,ze), (X0,Y0,ze), ra, rb, th)
            s.slope(mat, (X0,Y0,ze), (X0,Y1,ze), ra, ra, th); s.slope(mat, (X1,Y1,ze), (X1,Y0,ze), rb, rb, th)
        else:
            xc = (X0+X1)/2; ra, rb = (xc, Y0 + w, zr), (xc, Y1 - w, zr)
            s.slope(mat, (X1,Y1,ze), (X1,Y0,ze), ra, rb, th); s.slope(mat, (X0,Y0,ze), (X0,Y1,ze), rb, ra, th)
            s.slope(mat, (X1,Y0,ze), (X0,Y0,ze), ra, ra, th); s.slope(mat, (X0,Y1,ze), (X1,Y1,ze), rb, rb, th)
    def mirror_x(s):
        for b in s.bm.values():
            for v in b.verts: v.co.x = 10 - v.co.x
            for f in b.faces: f.normal_flip()
    def export(s, smooth=('thatch',)):
        out = {}
        for mat, b in s.bm.items():
            bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 3 or True]); b.normal_update(); uvl = b.loops.layers.uv['uv']
            if mat in smooth:
                bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=.002); b.normal_update()
            pos, nor, uv = [], [], []
            for f in b.faces:
                if f.calc_area() < 1e-6: continue
                loops = list(f.loops)[::-1]   # reflexia (x,y,z)->(x,z,y) inversează ordinea
                for l in loops:
                    c = l.vert.co; n = l.vert.normal if mat in smooth else f.normal
                    pos += [round(c.x, 3), round(c.z, 3), round(c.y, 3)]; nor += [round(n.x, 2), round(n.z, 2), round(n.y, 2)]; uv += [round(l[uvl].uv[0], 3), round(l[uvl].uv[1], 3)]
            out[mat] = dict(p=pos, n=nor, uv=uv)
        return out
    def to_blender(s, name):
        for mat, b in s.bm.items():
            me = bpy.data.meshes.new(f'{name}_{mat}'); b.to_mesh(me); ob = bpy.data.objects.new(f'{name}_{mat}', me); bpy.context.collection.objects.link(ob)

def door(m, x, y, w=1.1, h=2.0, z=.4, face='y'):
    if face == 'y':
        m.box('dark', x-w/2, y-.02, x+w/2, y+.03, z, z+h); m.box('wood', x-w/2-.12, y, x-w/2, y+.1, z, z+h+.12); m.box('wood', x+w/2, y, x+w/2+.12, y+.1, z, z+h+.12); m.box('wood', x-w/2-.12, y, x+w/2+.12, y+.1, z+h, z+h+.14)
        m.box('wood', x-w/2+.04, y+.03, x-.02, y+.08, z, z+h-.03)   # canat întredeschis
    else:
        m.box('dark', x-.02, y-w/2, x+.03, y+w/2, z, z+h); m.box('wood', x, y-w/2-.12, x+.1, y-w/2, z, z+h+.12); m.box('wood', x, y+w/2, x+.1, y+w/2+.12, z, z+h+.12); m.box('wood', x, y-w/2-.12, x+.1, y+w/2+.12, z+h, z+h+.14)
def window(m, x, y, w=.6, h=.7, z=2.0, face='y', shut=True):
    if face == 'y':
        m.box('dark', x-w/2, y-.02, x+w/2, y+.03, z, z+h); m.box('wood', x-w/2-.07, y, x+w/2+.07, y+.07, z-.08, z)
        if shut: m.box('wood', x-w/2-w*.55, y+.02, x-w/2, y+.07, z, z+h); m.box('wood', x+w/2, y+.02, x+w/2+w*.55, y+.07, z, z+h)
    else:
        m.box('dark', x-.02, y-w/2, x+.03, y+w/2, z, z+h); m.box('wood', x, y-w/2-.07, x+.07, y+w/2+.07, z-.08, z)
        if shut: m.box('wood', x+.02, y-w/2-w*.55, x+.07, y-w/2, z, z+h); m.box('wood', x+.02, y+w/2, x+.07, y+w/2+w*.55, z, z+h)

def house1(v):   # casă de lemn și nuiele lipite cu lut, acoperiș de paie
    m = Model()
    m.box('ashlar', 1.85, 2.35, 8.15, 7.65, -.3, .4)
    m.box('wattle', 2.0, 2.5, 8.0, 7.5, .4, 3.0, 'b')
    for x in (2.0, 3.5, 5.0, 6.5, 8.0):
        m.box('wood', x-.11, 7.46, x+.11, 7.6, .4, 3.1); m.box('wood', x-.11, 2.4, x+.11, 2.54, .4, 3.1)
    for y in (2.5, 4.2, 5.8, 7.5):
        m.box('wood', 7.96, y-.11, 8.1, y+.11, .4, 3.1); m.box('wood', 1.9, y-.11, 2.04, y+.11, .4, 3.1)
    for z in (.4, 1.75, 2.95):
        m.box('wood', 1.92, 7.47, 8.08, 7.6, z, z+.16); m.box('wood', 7.97, 2.42, 8.1, 7.58, z, z+.16)
    m.gable('thatch', 2.0, 2.5, 8.0, 7.5, 3.05, 2.9, ov=.75, axis='x', th=.42, end='wattle', n=(8, 5), wob=.09, seed=3 + v)
    m.log('thatch', 1.2, 5.0, 8.8, 5.0, 6.0, r=.26, n=7)
    for x in (1.6, 3.3, 5.0, 6.7, 8.4): m.log('wood', x, 4.55, x, 5.45, 6.2, r=.07)      # prăjini de coamă
    door(m, 3.4, 7.6, 1.05, 1.95, .4); window(m, 6.3, 7.6, .55, .6, 1.7)
    window(m, 8.1, 4.6, .55, .6, 1.7, 'x')
    # șopron lateral: stâlpi, acoperiș într-o apă
    if v == 0:
        for (x, y) in ((.7, 3.0), (.7, 6.6)): m.post('wood', x, y, 0, 2.1, .09)
        m.slope('thatch', (.35, 7.0, 1.95), (.35, 2.6, 1.95), (2.0, 2.6, 2.75), (2.0, 7.0, 2.75), .28, 5, 3, .06, 9)
        for k in range(5): m.log('wood', .9, 3.4 + k*.28, 1.8, 3.4 + k*.28, .14 + (k % 2)*.22, .12)
    else:
        for (x, y) in ((2.2, 8.9), (4.6, 8.9)): m.post('wood', x, y, 0, 2.2, .09)
        m.slope('thatch', (1.8, 9.3, 2.0), (5.0, 9.3, 2.0), (5.0, 7.5, 2.9), (1.8, 7.5, 2.9), .28, 5, 3, .06, 11)
    m.box('wood', 5.2, 7.9, 6.9, 8.25, .38, .46); m.post('wood', 5.35, 8.07, 0, .4, .06); m.post('wood', 6.75, 8.07, 0, .4, .06)   # laviță
    return m
def house2(v):   # casă tencuită pe soclu de piatră, acoperiș de țigle, portic
    m = Model()
    m.box('ashlar', 1.65, 1.85, 8.35, 7.35, -.3, .7)
    m.box('plaster', 1.8, 2.0, 8.2, 7.2, .7, 3.7, 'b')
    if v == 0:
        m.gable('tiles', 1.8, 2.0, 8.2, 7.2, 3.7, 2.0, ov=.45, axis='x', th=.2, end='plaster')
        m.log('tiles', 1.3, 4.6, 8.7, 4.6, 5.78, r=.16, n=6)
    else:
        m.hip('tiles', 1.8, 2.0, 8.2, 7.2, 3.7, 2.1, ov=.45)
    door(m, 3.1, 7.22, 1.1, 2.1, .7); window(m, 5.5, 7.22, .6, .75, 2.2); window(m, 7.0, 7.22, .6, .75, 2.2)
    window(m, 8.22, 3.4, .6, .75, 2.2, 'x'); window(m, 8.22, 5.8, .6, .75, 2.2, 'x')
    # portic de lemn pe fațadă, acoperit cu țigle
    m.box('ashlar', 1.8, 7.2, 8.2, 9.0, -.3, .28)
    for x in (2.0, 4.0, 6.0, 8.0): m.post('wood', x, 8.8, .28, 2.9, .11, 7); m.box('ashlar', x-.2, 8.6, x+.2, 9.0, .28, .5)
    m.box('wood', 1.85, 8.7, 8.15, 8.9, 2.9, 3.08)
    m.slope('tiles', (1.5, 9.25, 2.85), (8.5, 9.25, 2.85), (8.5, 7.2, 3.62), (1.5, 7.2, 3.62), .16)
    m.box('ashlar', 2.6, 8.95, 3.6, 9.35, -.3, .14)   # treaptă
    return m
def house3(v):   # parter de piatră cu prăvălie, etaj tencuit, acoperiș în patru ape, scară exterioară
    m = Model()
    m.box('ashlar', 1.5, 1.7, 8.5, 7.5, -.3, 3.3)
    m.box('plaster', 1.6, 1.8, 8.4, 7.4, 3.3, 6.0, 'b')
    m.box('ashlar', 1.45, 1.65, 8.55, 7.55, 3.2, 3.42)   # brâu
    m.hip('tiles', 1.6, 1.8, 8.4, 7.4, 6.0, 1.9, ov=.5)
    # prăvălie: deschidere largă cu tejghea de zid și copertină de lemn
    m.box('dark', 4.6, 7.48, 7.9, 7.53, .3, 2.7); m.box('ashlar', 4.6, 7.5, 6.6, 7.9, .0, 1.0); m.box('wood', 4.55, 7.48, 7.95, 7.62, 2.7, 2.9)
    for x in (4.7, 7.8): m.post('wood', x, 8.7, 0, 2.6, .09)
    m.slope('wood', (4.4, 8.95, 2.5), (8.1, 8.95, 2.5), (8.1, 7.5, 3.05), (4.4, 7.5, 3.05), .1)
    door(m, 2.9, 7.52, 1.1, 2.2, .1)
    for x in (2.6, 4.2, 5.8, 7.4): window(m, x, 7.42, .55, .8, 4.2)
    for y in (3.2, 5.8): window(m, 8.42, y, .55, .8, 4.2, 'x')
    # scară exterioară de lemn pe latura de est, cu podest
    for k in range(9): m.box('wood', 8.5, 2.0 + k*.42, 9.5, 2.42 + k*.42, .0 + k*.36, .36 + k*.36 if k < 8 else 3.3)
    m.box('wood', 8.5, 5.78, 9.5, 7.4, 3.14, 3.3); 
    for y in (5.9, 7.3): m.post('wood', 9.4, y, 0, 4.2, .08)
    m.box('wood', 9.34, 5.8, 9.46, 7.4, 4.1, 4.22); door(m, 8.42, 6.6, .9, 1.9, 3.3, 'x')
    if v == 1: m.box('ashlar', 1.5, 7.5, 4.0, 9.2, -.3, .9, ''); 
    return m

OUT = sys.argv[sys.argv.index('--') + 1]; H = {}
for lv, fn in ((1, house1), (2, house2), (3, house3)):
    for v in (0, 1, 2):
        m = fn(v % 2)
        if v == 2: m.mirror_x()
        if v == 0: m.to_blender(f'casa{lv}')
        H[f'h{lv}_{v}'] = m.export(); print('house', lv, v, {k: len(d['p']) // 9 for k, d in H[f'h{lv}_{v}'].items()})
json.dump(H, open(OUT + '/houses.json', 'w'), separators=(',', ':'))
bpy.ops.wm.save_as_mainfile(filepath=OUT + '/houses.blend')
