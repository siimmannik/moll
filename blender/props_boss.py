"""Bossid MÖLLile (tegelased vaatavad -Y suunas, Z üles).
Osad: legL/legR (origin puusas), armL/armR (origin õlas), head (origin pealael), tent0..7 (kombitsad, origin juures), spin (tiirlevad asjad)."""
import bpy, bmesh, math, random
from mathutils import Vector
from props import *
from props import _fin
from props_kit import Rig, export_rig

def crown(z, r, gold=None, gem='#ff3040', pts=6):
    g = gold or M('#f0c040', rough=0.3, metallic=0.85)
    cyl(r, 0.22, (0, 0, z + 0.11), g, verts=pts * 2)
    for k in range(pts):
        a = k / pts * math.pi * 2
        cone(0.1 * r / 0.45, 0.32 * r / 0.45, (math.cos(a) * r * 0.92, math.sin(a) * r * 0.92, z + 0.36 * r / 0.45), g, verts=4)
        sphere(0.04 * r / 0.45, (math.cos(a) * r * 0.92, math.sin(a) * r * 0.92, z + 0.54 * r / 0.45), g, 6, 4)
        sphere(0.05 * r / 0.45, (math.cos(a + 0.52) * r * 1.0, math.sin(a + 0.52) * r * 1.0, z + 0.11), M(gem, rough=0.2, emissive=gem, strength=0.4), 6, 4)

def rivets(p0, p1, n, r, mat):
    for k in range(n):
        t = (k + 0.5) / n; sphere(r, tuple(p0[i] + (p1[i] - p0[i]) * t for i in range(3)), mat, 6, 4)

def stripes(cx, y, cz, w, h, n, rot=0.0):
    blk = M('#1a1a1a'); yel = M('#f2c11a')
    for k in range(n): box((w / n, 0.03, h), (cx - w / 2 + w / n * (k + 0.5), y, cz), yel if k % 2 else blk, rot=(0, 0.6, 0))

# ------------------------------------------------------------------ LINN: HIIDROBOT
def b_robot():
    reset(); rig = Rig(); random.seed(5)
    red = M('#a8322a', rough=0.5, metallic=0.45); rd = M('#6a1c18', rough=0.6, metallic=0.4); steel = M('#8a8f9c', rough=0.35, metallic=0.75); dark = M('#2a2d34', rough=0.5, metallic=0.5)
    rust = M('#7a4a28', rough=0.95); glow = M('#ff3020', emissive='#ff2010', strength=2.2); org = M('#ff9020', emissive='#ff8010', strength=1.4); yel = M('#f2c11a', rough=0.5)
    # kere = prügikonteiner
    lathe([(1.0, 2.25), (1.25, 2.4), (1.35, 3.0), (1.4, 3.8), (1.32, 4.2), (1.1, 4.3)], 4, (0, 0, 0), red, twist=0.0)
    from mathutils import Matrix
    PARTS[-1].data.transform(Matrix.Diagonal((1.0, 0.78, 1.0, 1.0)) @ Matrix.Rotation(math.pi / 4, 4, 'Z'))
    for z in (2.6, 3.2, 3.8): box((2.06, 1.62, 0.08), (0, 0, z), rd)
    for x in (-0.7, 0, 0.7): box((0.1, 1.62, 1.7), (x, 0, 3.25), rd)
    stripes(0, -0.83, 2.45, 1.8, 0.2, 9)
    box((0.9, 0.04, 0.5), (0, -0.83, 3.5), M('#e8e8e0'))   # silt
    for k in range(3): box((0.16, 0.05, 0.26), (-0.25 + k * 0.25, -0.85, 3.5), M('#2a7a3a'))   # taaskasutusmärk
    for (x, z) in [(-0.8, 2.9), (0.6, 3.9), (0.3, 2.7), (-0.4, 4.0)]:
        sphere(0.12, (x, -0.79, z), rust, 7, 5, scale=(1.6, 0.12, 0.8))
    for z in (2.55, 4.05):
        rivets((-0.95, -0.82, z), (0.95, -0.82, z), 8, 0.035, steel)
    # selg: korstnad
    for x in (-0.45, 0.45):
        seg((x, 0.75, 3.5), (x, 0.95, 5.0), 0.12, dark, verts=10); cyl(0.15, 0.1, (x, 0.97, 5.02), steel, verts=10)
        sphere(0.2, (x, 1.0, 5.2), M('#3a3a3a', rough=1.0), 7, 5)
    # vaagen + puusalüli
    box((1.9, 1.3, 0.3), (0, 0, 2.15), dark, bevel=0.06)
    rig.group('body')
    # pea: juhikabiin, visiir, vilkurid, kroon
    box((1.3, 1.0, 0.75), (0, -0.05, 4.75), red, bevel=0.1)
    box((1.1, 0.06, 0.28), (0, -0.56, 4.8), glow, bevel=0.03)
    for x in (-0.3, 0.3): sphere(0.13, (x, -0.58, 4.8), M('#ffffff', emissive='#ffb0a0', strength=2.5), 8, 5)
    box((1.36, 1.06, 0.08), (0, -0.05, 5.1), steel)
    for x in (-0.5, 0.5): cyl(0.1, 0.16, (x, 0.0, 5.22), org, verts=10)
    seg((0.35, 0.3, 5.1), (0.55, 0.4, 5.8), 0.025, steel, verts=5); sphere(0.06, (0.55, 0.4, 5.82), glow, 6, 4)
    box((1.1, 0.1, 0.18), (0, -0.58, 4.45), dark)
    for k in range(6): box((0.08, 0.12, 0.12), (-0.4 + k * 0.16, -0.62, 4.45), M('#e8e0c8'))   # hambad
    crown(5.14, 0.45, gem='#ff3040')
    rig.group('head', (0, 0, 5.0))
    # jalad
    for s in (-1, 1):
        x = s * 0.72
        sphere(0.38, (x, 0, 2.1), dark, 10, 7)
        box((0.55, 0.62, 0.95), (x, 0, 1.55), red, bevel=0.08)
        seg((x + s * 0.33, -0.1, 1.9), (x + s * 0.33, -0.15, 0.9), 0.06, steel, verts=8)
        sphere(0.3, (x, -0.05, 1.0), dark, 10, 7)
        box((0.48, 0.55, 0.8), (x, 0, 0.6), rd, bevel=0.08)
        box((0.82, 1.25, 0.32), (x, -0.22, 0.16), dark, bevel=0.06)
        for k in range(4): box((0.84, 0.12, 0.1), (x, -0.75 + k * 0.32, 0.03), M('#111111'))
        stripes(x, -0.86, 0.22, 0.7, 0.14, 5)
        rig.group('legL' if s > 0 else 'legR', (x, 0, 2.1))
    # parem käsi: haarats
    sh = (-1.55, 0, 3.85)
    sphere(0.42, sh, dark, 10, 7); box((0.5, 0.5, 1.0), (-1.62, 0, 3.15), red, bevel=0.08)
    seg((-1.62, 0.2, 3.7), (-1.62, 0.15, 2.4), 0.05, steel, verts=6)
    sphere(0.28, (-1.62, 0, 2.6), dark, 8, 6); box((0.45, 0.45, 0.9), (-1.62, -0.1, 2.05), rd, bevel=0.06)
    cyl(0.3, 0.2, (-1.62, -0.1, 1.55), steel, verts=12)
    for k in range(3):
        a = k / 3 * math.pi * 2
        seg((-1.62 + math.cos(a) * 0.2, -0.1 + math.sin(a) * 0.2, 1.48), (-1.62 + math.cos(a) * 0.38, -0.1 + math.sin(a) * 0.38, 1.0), 0.07, steel, verts=6)
        cone(0.08, 0.3, (-1.62 + math.cos(a) * 0.3, -0.1 + math.sin(a) * 0.3, 0.86), steel, verts=6, rot=(math.pi, 0, 0))
    rig.group('armR', sh)
    # vasak käsi: lammutuskuul
    sh2 = (1.55, 0, 3.85)
    sphere(0.42, sh2, dark, 10, 7); box((0.5, 0.5, 1.0), (1.62, 0, 3.15), red, bevel=0.08)
    sphere(0.28, (1.62, 0, 2.6), dark, 8, 6); box((0.45, 0.45, 0.8), (1.62, 0, 2.1), rd, bevel=0.06)
    for k in range(4): torus(0.08, 0.025, (1.62, 0, 1.6 - k * 0.14), steel, rot=(0 if k % 2 else math.pi / 2, 0, 0), seg=8, rseg=4)
    ico(0.45, (1.62, 0, 0.9), dark, sub=2)
    for k in range(10):
        v = Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))).normalized()
        cone(0.1, 0.28, (1.62 + v.x * 0.45, v.y * 0.45, 0.9 + v.z * 0.45), steel, verts=5, rot=v.to_track_quat('Z', 'Y').to_euler())
    rig.group('armL', sh2)
    return export_rig('b_robot', rig, nose='-Y')

# ------------------------------------------------------------------ FARM: HIIDSIGA (metssiga tunkedes)
def b_siga():
    reset(); rig = Rig(); random.seed(6)
    pink = M('#e8909c', rough=0.85); pd = M('#c06a78', rough=0.85); bris = M('#6a3a30', rough=1.0); denim = M('#3a5a9a', rough=0.9); dd = M('#2a4070'); gold = M('#f0c040', rough=0.3, metallic=0.85)
    hoof = M('#3a2a24'); mud = M('#6a4a2a', rough=1.0); tusk = M('#f4ecd8', rough=0.5); eye = M('#ff3020', emissive='#ff2010', strength=1.2)
    sphere(1.0, (0, 0.1, 2.0), pink, 22, 14, scale=(1.35, 2.0, 1.2), smooth=True)
    sphere(1.0, (0, 0.25, 1.62), denim, 22, 12, scale=(1.45, 1.9, 0.98), smooth=True)   # tunked
    for s in (-1, 1):
        seg((s * 0.7, -1.0, 2.0), (s * 0.55, 0.9, 3.05), 0.09, dd, verts=6)   # traksid
        cyl(0.13, 0.05, (s * 0.72, -1.25, 2.05), gold, verts=10, rot=(math.pi / 2 - 0.3, 0, 0))
    box((0.6, 0.05, 0.55), (0.0, -1.62, 1.85), dd, rot=(0.35, 0, 0))   # tasku
    box((0.3, 0.03, 0.3), (0.45, 1.85, 1.6), M('#c8a050'), rot=(-0.3, 0, 0.3))   # paik
    for k in range(14):   # turjaharjased
        t = k / 13; y = -1.2 + t * 2.6; z = 3.15 - abs(t - 0.35) * 0.8
        cone(0.18, 0.55 - abs(t - 0.4) * 0.3, (random.uniform(-0.08, 0.08), y, z), bris, verts=5, rot=(0.4, random.uniform(-0.3, 0.3), 0))
    for (x, y, z) in [(1.1, 0.8, 1.7), (-1.0, -0.4, 2.2), (0.7, 1.6, 2.4)]: sphere(0.3, (x, y, z), mud, 7, 5, scale=(0.4, 1.2, 1))
    for k in range(5):   # keerdsaba
        a = k * 1.3; seg((math.cos(a) * 0.15, 2.05 + k * 0.05, 2.6 + math.sin(a) * 0.15), (math.cos(a + 1.3) * 0.15, 2.1 + k * 0.05, 2.6 + math.sin(a + 1.3) * 0.15), 0.06, pd, verts=5)
    rig.group('body')
    # pea
    sphere(0.95, (0, -2.0, 2.55), pink, 18, 12, scale=(1.0, 0.95, 0.9), smooth=True)
    cyl(0.48, 0.5, (0, -2.95, 2.35), pink, verts=16, rot=(math.pi / 2, 0, 0))
    cyl(0.5, 0.06, (0, -3.2, 2.35), pd, verts=16, rot=(math.pi / 2, 0, 0))
    for x in (-0.17, 0.17): cyl(0.1, 0.08, (x, -3.23, 2.37), M('#3a1a1a'), verts=8, rot=(math.pi / 2, 0, 0))
    torus(0.2, 0.04, (0, -3.26, 2.1), gold, rot=(math.pi / 2, 0, 0), seg=12, rseg=5)
    for s in (-1, 1):
        seg((s * 0.38, -2.9, 2.05), (s * 0.55, -3.15, 2.55), 0.09, tusk, verts=6, r2=0.03)   # kihvad
        sphere(0.13, (s * 0.38, -2.75, 2.85), M('#ffffff'), 8, 6); sphere(0.08, (s * 0.38, -2.86, 2.86), eye, 6, 4)
        box((0.36, 0.08, 0.1), (s * 0.36, -2.82, 3.05), bris, rot=(0, s * 0.45, 0))   # vihased kulmud
        cone(0.32, 0.6, (s * 0.6, -1.85, 3.35), pink, verts=6, rot=(0.3, s * 0.6, 0)); cone(0.2, 0.45, (s * 0.6, -1.88, 3.32), pd, verts=6, rot=(0.3, s * 0.6, 0))
    box((0.5, 0.08, 0.08), (0, -2.92, 1.98), M('#3a1a1a'))
    for k in range(4): cone(0.07, 0.25, (random.uniform(-0.3, 0.3), -1.7, 3.45), bris, verts=4, rot=(0.6, 0, random.uniform(-0.4, 0.4)))
    crown(3.4, 0.5)
    rig.group('head', (0, -2.0, 3.3))
    for (nm, x, y) in [('legFL', 0.75, -1.2), ('legFR', -0.75, -1.2), ('legBR', -0.75, 1.3), ('legBL', 0.75, 1.3)]:
        cyl(0.42, 1.2, (x, y, 1.0), pink, verts=12, r2=0.5)
        cyl(0.36, 0.5, (x, y, 0.25), pink, verts=12)
        cyl(0.4, 0.22, (x, y - 0.05, 0.11), hoof, verts=12)
        box((0.06, 0.5, 0.24), (x, y - 0.25, 0.12), M('#1a1210'))
        rig.group(nm, (x, y, 1.5))
    return export_rig('b_siga', rig, nose='-Y')

# ------------------------------------------------------------------ KOSMOS: TULNUKATE KUNINGAS
def b_alien():
    reset(); rig = Rig(); random.seed(7)
    grn = M('#6fe07a', rough=0.6); gd = M('#3f9a48', rough=0.6); arm = M('#c8ccd8', rough=0.25, metallic=0.85); purp = M('#6a2aa8', rough=0.5, metallic=0.3); cape = M('#4a1a7a', rough=0.8)
    cy = M('#40f0ff', emissive='#40e0ff', strength=2.2); blk = M('#0a0a12', rough=0.15); brain = M('#f0a0c0', rough=0.6)
    # kere: soomus
    lathe([(0.55, 2.3), (0.85, 2.6), (1.0, 3.2), (1.05, 3.7), (0.7, 4.0), (0.3, 4.1)], 16, (0, 0, 0), arm)
    lathe([(0.6, 2.25), (0.75, 2.45), (0.62, 2.6)], 16, (0, 0, 0), purp)
    cyl(0.28, 0.12, (0, -0.95, 3.35), cy, verts=16, rot=(math.pi / 2, 0, 0)); torus(0.3, 0.05, (0, -0.98, 3.35), purp, rot=(math.pi / 2, 0, 0), seg=16, rseg=5)
    for s in (-1, 1):
        for k in range(3): box((0.5, 0.06, 0.1), (s * 0.5, -0.88 + abs(k - 1) * 0.04, 2.8 + k * 0.18), purp, rot=(0, 0, s * 0.15))
    # keep + kõrge krae
    bm = bmesh.new(); rows = []
    for i in range(6):
        z = 4.0 - i * 0.75; r = 0.9 + i * 0.22; row = []
        for j in range(9):
            a = math.pi * (0.1 + 0.8 * j / 8); row.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r * 0.6 + 0.35 + i * 0.05, z + 0.1 * math.sin(j * 1.7 + i))))
        rows.append(row)
    for i in range(5):
        for j in range(8): bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]))
    me = bpy.data.meshes.new('cape'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('cape', me); bpy.context.collection.objects.link(o); _fin(o, 'cape', cape)
    for s in (-1, 1): poly([(0, 0), (0.5, 1.2), (0.0, 0.9)], 0.06, (s * 0.35, 0.25, 4.05), purp, rot=(0.2, 0, s * 0.5 - (0 if s > 0 else math.pi)))
    # õlakaitsmed
    for s in (-1, 1):
        sphere(0.5, (s * 1.1, 0, 3.85), arm, 12, 8, scale=(1, 1, 0.65))
        for k in range(3): cone(0.08, 0.4, (s * (0.9 + k * 0.2), 0, 4.15), purp, verts=6)
    box((1.3, 0.5, 0.3), (0, 0, 2.2), purp, bevel=0.08)
    rig.group('body')
    # pea: suur kolp, kolm silma, klaaskuppel ajuga
    cyl(0.22, 0.5, (0, 0, 4.25), gd, verts=10)
    sphere(1.0, (0, -0.05, 4.95), grn, 20, 14, scale=(0.75, 0.75, 0.9), smooth=True)
    sphere(1.0, (0, -0.35, 4.55), grn, 14, 10, scale=(0.45, 0.4, 0.35), smooth=True)   # lõug
    for (x, z, r) in [(-0.33, 4.85, 0.22), (0.33, 4.85, 0.22), (0, 5.2, 0.15)]:
        sphere(r, (x, -0.66, z), blk, 12, 8, scale=(1.2, 0.5, 1.6) if r > 0.2 else (1, 0.5, 1), smooth=True)
        sphere(r * 0.25, (x + 0.04, -0.75, z + r * 0.4), M('#ffffff', emissive='#ffffff', strength=1.0), 6, 4)
    box((0.3, 0.05, 0.04), (0, -0.7, 4.42), gd)
    ico(0.55, (0, 0.05, 5.6), brain, sub=3, scale=(1, 1, 0.75), amp=0.07, freq=6, seed=3, smooth=True)
    sphere(0.7, (0, 0.05, 5.55), M('#bfe8ff', rough=0.05, metallic=0.1), 18, 10, scale=(1, 1, 0.85))
    o = PARTS[-1]; bsdf = o.data.materials[0].node_tree.nodes['Principled BSDF']; bsdf.inputs['Alpha'].default_value = 0.3
    try: o.data.materials[0].surface_render_method = 'BLENDED'
    except Exception: o.data.materials[0].blend_method = 'BLEND'
    torus(0.68, 0.06, (0, 0.05, 5.32), arm, seg=20, rseg=5)
    for s in (-1, 1): seg((s * 0.6, 0.05, 5.4), (s * 0.95, 0.1, 6.1), 0.03, arm, verts=5); sphere(0.08, (s * 0.95, 0.1, 6.12), cy, 8, 5)
    crown(6.15, 0.3, gem='#40f0ff')
    rig.group('head', (0, 0, 6.05))
    # jalad
    for s in (-1, 1):
        x = s * 0.45
        cyl(0.24, 1.1, (x, 0, 1.6), gd, verts=10, r2=0.3); sphere(0.26, (x, -0.05, 1.05), arm, 10, 7)
        cyl(0.3, 0.9, (x, 0, 0.55), arm, verts=12, r2=0.24); box((0.5, 0.85, 0.22), (x, -0.15, 0.11), arm, bevel=0.06)
        box((0.52, 0.06, 0.08), (x, -0.58, 0.18), cy)
        rig.group('legL' if s > 0 else 'legR', (x, 0, 2.15))
    # parem käsi: kiirpüss
    sh = (-1.2, 0, 3.7)
    seg(sh, (-1.3, 0, 2.7), 0.18, gd, verts=10); sphere(0.2, (-1.3, 0, 2.7), arm, 8, 6)
    seg((-1.3, 0, 2.7), (-1.35, -0.3, 1.95), 0.16, gd, verts=10)
    cyl(0.22, 0.9, (-1.35, -0.6, 1.9), arm, verts=12, rot=(math.pi / 2, 0, 0)); cyl(0.16, 0.5, (-1.35, -1.2, 1.9), purp, verts=12, rot=(math.pi / 2, 0, 0))
    for k in range(3): torus(0.17, 0.03, (-1.35, -1.0 - k * 0.15, 1.9), cy, rot=(math.pi / 2, 0, 0), seg=12, rseg=4)
    sphere(0.14, (-1.35, -1.47, 1.9), cy, 10, 6)
    rig.group('armR', sh)
    sh2 = (1.2, 0, 3.7)
    seg(sh2, (1.35, -0.2, 2.8), 0.18, gd, verts=10); seg((1.35, -0.2, 2.8), (1.4, -0.7, 3.4), 0.15, gd, verts=10)
    sphere(0.2, (1.4, -0.75, 3.5), grn, 8, 6)
    for k in range(3): seg((1.4, -0.75, 3.55), (1.4 + (k - 1) * 0.15, -0.8, 3.95), 0.05, grn, verts=5)
    sphere(0.28, (1.4, -0.85, 4.15), cy, 12, 8)   # energiakera peos
    rig.group('armL', sh2)
    return export_rig('b_alien', rig, nose='-Y')

# ------------------------------------------------------------------ PIRAAT: KRAKEN (silmaklapi ja kübaraga)
def b_kraken():
    reset(); rig = Rig(); random.seed(8)
    pr = M('#8a3fb8', rough=0.55); pd = M('#5a2480', rough=0.6); pl = M('#e0a0ff', rough=0.5); blk = M('#111111'); gold = M('#e0b64a', rough=0.3, metallic=0.8); yel = M('#fff3a0', emissive='#fff080', strength=0.6)
    lathe([(0.0, 1.2), (1.1, 1.35), (1.5, 1.9), (1.55, 2.6), (1.4, 3.3), (1.0, 3.9), (0.45, 4.25), (0.0, 4.32)], 20, (0, 0, 0), pr, smooth=True)
    for k in range(26):
        a = random.uniform(0, math.pi * 2); z = random.uniform(1.9, 3.9); r = {1.9: 1.5}.get(z, 1.55 - abs(z - 2.6) * 0.35)
        sphere(random.uniform(0.08, 0.17), (math.cos(a) * r, math.sin(a) * r, z), pd if k % 3 else pl, 7, 5, scale=(1, 1, 0.6))
    # silmad: üks klapiga
    sphere(0.42, (0.62, -1.25, 2.4), yel, 14, 10, scale=(1, 0.6, 1)); sphere(0.18, (0.62, -1.5, 2.36), blk, 10, 6, scale=(0.8, 0.5, 1.3))
    box((0.95, 0.12, 0.2), (0.6, -1.4, 2.82), pd, rot=(0.3, -0.3, -0.35))   # vihane kulm
    cyl(0.4, 0.12, (-0.62, -1.4, 2.4), blk, verts=14, rot=(math.pi / 2 - 0.3, 0, -0.35))   # silmaklapp
    torus(1.55, 0.04, (0, 0, 2.6), blk, rot=(0.55, 0, 0), seg=28, rseg=4)
    # nokk
    cone(0.3, 0.5, (0, -1.25, 1.55), M('#2a2020'), verts=8, rot=(math.pi / 2 + 0.7, 0, 0))
    # ripsmed / kõrvad ehk uimed
    for s in (-1, 1): poly([(0, 0), (0.9, 0.5), (0.7, -0.2), (0.0, -0.5)], 0.06, (s * 1.35, 0.1, 3.4), pd, rot=(math.pi / 2, 0, (0 if s > 0 else math.pi)))
    rig.group('body')
    # kolmnurkkübar pealuuga
    hat = M('#1e1a22', rough=0.8)
    cyl(1.25, 0.14, (0, 0, 4.25), hat, verts=3, rot=(0, 0, -math.pi / 2)); cyl(0.78, 0.7, (0, 0.05, 4.6), hat, verts=12, r2=0.62)
    for k in range(3):
        a = k / 3 * math.pi * 2 - math.pi / 2; box((1.25, 0.1, 0.36), (math.cos(a) * 0.72, math.sin(a) * 0.72, 4.45), hat, rot=(0, 0, a + math.pi / 2))
        box((1.3, 0.03, 0.06), (math.cos(a) * 0.78, math.sin(a) * 0.78, 4.62), gold, rot=(0, 0, a + math.pi / 2))
    sphere(0.2, (0, -0.8, 4.65), M('#f4f0e6'), 8, 6); box((0.3, 0.02, 0.06), (0, -0.84, 4.45), M('#f4f0e6'), rot=(0, 0.6, 0)); box((0.3, 0.02, 0.06), (0, -0.84, 4.45), M('#f4f0e6'), rot=(0, -0.6, 0))
    poly([(0, 0), (0.25, 0.9), (0.4, 0.2)], 0.03, (0.6, 0.35, 4.85), M('#e04040'), rot=(math.pi / 2, 0, 0.4))   # sulg
    rig.group('head', (0, 0, 4.6))
    # kombitsad
    for i in range(8):
        a = (i + 0.5) / 8 * math.pi * 2 + math.pi / 2
        d = Vector((math.cos(a), math.sin(a), 0)); base = Vector((d.x * 0.9, d.y * 0.9, 1.35))
        pts = [base]; r = 0.34
        for k in range(1, 8):
            t = k / 7; out = 0.9 + t * 2.2; z = 1.35 - min(t * 3, 1) * 1.2 + max(0, t - 0.7) * 1.6 * (1 if i % 2 else 0.6)
            curl = max(0, t - 0.75) * 2.2; pts.append(Vector((d.x * (out - curl * 0.4), d.y * (out - curl * 0.4), max(0.12, z))))
        for k in range(len(pts) - 1):
            r0 = 0.34 * (1 - k / 7) + 0.05; r1 = 0.34 * (1 - (k + 1) / 7) + 0.05
            seg(tuple(pts[k]), tuple(pts[k + 1]), r0, pr if k % 2 else pd, verts=9, r2=r1)
            m = (pts[k] + pts[k + 1]) / 2
            if k < 6: sphere(r1 * 0.45, (m.x - d.x * 0.0, m.y, m.z - r1 * 0.8), pl, 6, 4, scale=(1, 1, 0.5))
        sphere(0.07, tuple(pts[-1]), pd, 6, 4)
        rig.group('tent%d' % i, tuple(base))
    return export_rig('b_kraken', rig, nose='-Y')

# ------------------------------------------------------------------ VÕLURIKOOL: TUME VÕLUR
def b_volur():
    reset(); rig = Rig(); random.seed(9)
    robe = M('#2a1240', rough=0.8); rd = M('#1a0a2a', rough=0.85); gold = M('#e0b64a', rough=0.3, metallic=0.8); bone = M('#efe6d0', rough=0.6)
    eye = M('#70ff60', emissive='#50ff40', strength=3.0); rune = M('#b060ff', emissive='#a040ff', strength=1.8); beard = M('#d8d8e0', rough=0.9); skin = M('#8a9a8a', rough=0.8)
    lathe([(0.55, 0.35), (1.05, 0.38), (0.95, 1.2), (0.75, 2.0), (0.62, 2.6), (0.75, 3.0), (0.5, 3.2)], 18, (0, 0, 0), robe, smooth=True)
    for k in range(18):   # sakiline äär
        a = k / 18 * math.pi * 2; cone(0.18, 0.5, (math.cos(a) * 1.0, math.sin(a) * 1.0, 0.25), rd, verts=4, rot=(math.pi, 0, 0))
    torus(1.0, 0.04, (0, 0, 0.55), gold, seg=24, rseg=4)
    for k in range(16):
        a = k / 16 * math.pi * 2; box((0.05, 0.08, 0.16), (math.cos(a) * 1.0, math.sin(a) * 1.0, 0.75), rune, rot=(0, 0, a))
    torus(0.7, 0.06, (0, 0, 1.9), M('#4a2a1a'), seg=18, rseg=4)   # vöö
    sphere(0.15, (0, -0.72, 1.9), bone, 8, 6); for_eyes = [sphere(0.035, (x, -0.84, 1.92), eye, 5, 4) for x in (-0.05, 0.05)]
    for s in (-1, 1):   # pealuu-õlakud
        sphere(0.38, (s * 0.75, 0, 2.95), M('#3a3040', rough=0.5, metallic=0.5), 10, 7, scale=(1, 1, 0.7))
        sphere(0.2, (s * 0.85, -0.2, 3.15), bone, 8, 6)
        for x in (-0.06, 0.06): sphere(0.04, (s * 0.85 + x, -0.38, 3.17), blk := M('#111111'), 5, 4)
        for k in range(3): cone(0.06, 0.3, (s * (0.6 + k * 0.17), 0.05, 3.25), bone, verts=5, rot=(0, s * 0.4, 0))
    rig.group('body')
    # kapuuts: sees pimedus, helendavad silmad, pikk habe
    lathe([(0.55, 3.0), (0.62, 3.4), (0.55, 3.8), (0.3, 4.15), (0.0, 4.5)], 14, (0, 0.05, 0), robe, smooth=True)
    cone(0.25, 0.6, (0, 0.35, 4.45), robe, verts=8, rot=(0.9, 0, 0))
    sphere(0.42, (0, -0.25, 3.5), M('#050208', rough=1.0), 12, 8, scale=(0.9, 0.6, 1))
    for x in (-0.15, 0.15): sphere(0.07, (x, -0.52, 3.58), eye, 8, 5, scale=(1.3, 0.6, 0.7))
    cone(0.35, 1.1, (0, -0.5, 2.85), beard, verts=8, rot=(math.pi - 0.15, 0, 0))
    rig.group('head', (0, 0, 4.1))
    # parem käsi: sau orbiga
    sh = (-0.75, 0, 2.9)
    cyl(0.25, 1.0, (-0.95, -0.15, 2.35), robe, verts=10, r2=0.35, rot=(0.25, 0.3, 0)); sphere(0.14, (-1.05, -0.35, 1.9), skin, 8, 6)
    seg((-1.05, -0.4, 0.3), (-1.05, -0.4, 3.9), 0.06, M('#3a2414'), verts=8)
    for k in range(4):
        a = k / 4 * math.pi * 2; seg((-1.05, -0.4, 3.9), (-1.05 + math.cos(a) * 0.22, -0.4 + math.sin(a) * 0.22, 4.25), 0.03, M('#3a2414'), verts=5)
    ico(0.2, (-1.05, -0.4, 4.15), eye, sub=2)
    rig.group('armR', sh)
    # vasak käsi: lahtine loitsuraamat
    sh2 = (0.75, 0, 2.9)
    cyl(0.25, 1.0, (1.0, -0.3, 2.4), robe, verts=10, r2=0.35, rot=(0.8, -0.2, 0)); sphere(0.14, (1.1, -0.7, 2.1), skin, 8, 6)
    box((0.5, 0.36, 0.05), (1.1, -0.85, 2.25), M('#5a1a1a'), rot=(0.3, 0, 0.15)); box((0.46, 0.32, 0.04), (1.1, -0.86, 2.29), M('#efe2c0'), rot=(0.3, 0, 0.15))
    for k in range(3): box((0.36, 0.01, 0.02), (1.1, -0.88 + k * 0.05, 2.31 + k * 0.02), rune, rot=(0.3, 0, 0.15))
    rig.group('armL', sh2)
    # ümber tiirlevad raamatud + küünlad
    for k in range(3):
        a = k / 3 * math.pi * 2; x, y = math.cos(a) * 1.7, math.sin(a) * 1.7
        box((0.45, 0.32, 0.12), (x, y, 2.6 + k * 0.25), M(['#7a1a1a', '#1a4a7a', '#2a6a2a'][k]), rot=(0.3, 0.2, a))
        box((0.42, 0.28, 0.08), (x, y, 2.6 + k * 0.25), M('#efe2c0'), rot=(0.3, 0.2, a))
        cyl(0.05, 0.25, (x * 0.7 + y * 0.3, y * 0.7 - x * 0.3, 3.4), M('#f0e6c8'), verts=6); cone(0.04, 0.12, (x * 0.7 + y * 0.3, y * 0.7 - x * 0.3, 3.58), M('#ffd060', emissive='#ffb030', strength=2.0), verts=5)
    rig.group('spin', (0, 0, 2.8))
    return export_rig('b_volur', rig, nose='-Y')

# ------------------------------------------------------------------ KRÜPT: LUUKUNINGAS
def b_kuningas():
    reset(); rig = Rig(); random.seed(11)
    bone = M('#efe6d0', rough=0.65); bd = M('#b8ac8c', rough=0.75); dark = M('#17121c', rough=1.0); gold = M('#f0c040', rough=0.3, metallic=0.85)
    cape = M('#6a1420', rough=0.85); cd = M('#3e0a14', rough=0.9); iron = M('#565c6a', rough=0.4, metallic=0.75); eye = M('#70ff60', emissive='#50ff40', strength=3.0)
    purp = M('#4a2470', rough=0.7); fur = M('#e8e2d4', rough=1.0)
    # selgroog + vaagen
    for k in range(7): cyl(0.17 - k * 0.006, 0.17, (0, 0.08, 2.25 + k * 0.24), bone if k % 2 else bd, verts=8)
    sphere(0.55, (0, 0.02, 2.1), bone, 12, 8, scale=(1.15, 0.7, 0.55))
    for s in (-1, 1): sphere(0.3, (s * 0.42, -0.02, 2.02), bd, 10, 6, scale=(1, 0.8, 0.9))
    box((0.5, 0.06, 0.75), (0, -0.4, 1.75), purp, rot=(0.08, 0, 0)); box((0.5, 0.07, 0.08), (0, -0.42, 2.08), gold); cone(0.25, 0.3, (0, -0.42, 1.28), purp, verts=4, rot=(math.pi, 0, 0))
    sphere(0.11, (0, -0.46, 2.08), bone, 8, 6)   # vööpannal = pisike kolju
    # roided: kaared mõlemal pool
    for k in range(5):
        z = 3.72 - k * 0.27; w = 0.95 - abs(k - 1.2) * 0.1
        for s in (-1, 1):
            pts = [(0, 0.12, z + 0.06), (s * w * 0.7, 0.22, z + 0.02), (s * w, -0.12, z - 0.05), (s * w * 0.75, -0.5, z - 0.12), (s * 0.12, -0.6, z - 0.1)]
            for i in range(len(pts) - 1): seg(pts[i], pts[i + 1], 0.065, bone if k % 2 == 0 else bd, verts=6)
    box((0.2, 0.1, 1.15), (0, -0.6, 3.2), bone, bevel=0.03)   # rinnak
    sphere(0.22, (0, -0.25, 3.25), M('#70ff60', emissive='#40ff50', strength=2.0), 10, 7)   # helendav süda roiete sees
    # rangluud + kaelus
    for s in (-1, 1): seg((0, -0.3, 3.95), (s * 1.05, 0, 4.0), 0.08, bone, verts=6)
    torus(0.42, 0.14, (0, 0.02, 4.02), fur, seg=14, rseg=6)
    # rebenenud keep
    bm = bmesh.new(); rows = []
    for i in range(7):
        z = 4.0 - i * 0.62; r = 1.05 + i * 0.16; row = []
        for j in range(11):
            a = math.pi * (0.06 + 0.88 * j / 10); zz = z + 0.1 * math.sin(j * 1.9 + i)
            if i == 6: zz += random.uniform(0.0, 0.55) if j % 2 else -0.15
            row.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r * 0.55 + 0.32 + i * 0.07, max(0.12, zz))))
        rows.append(row)
    for i in range(6):
        for j in range(10):
            f = bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j])); f.material_index = 1 if i >= 5 else 0
    me = bpy.data.meshes.new('cape'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('cape', me); bpy.context.collection.objects.link(o); _fin(o, 'cape', cape); o.data.materials.append(cd)
    md = o.modifiers.new('sol', 'SOLIDIFY'); md.thickness = 0.03; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='sol')
    # luust õlakud: kolju + ogad
    for s in (-1, 1):
        sphere(0.5, (s * 1.2, 0.02, 4.05), bd, 12, 8, scale=(1.05, 0.95, 0.7))
        sphere(0.27, (s * 1.3, -0.3, 4.2), bone, 10, 7); box((0.2, 0.14, 0.14), (s * 1.3, -0.42, 4.0), bone, bevel=0.02)
        for x in (-0.09, 0.09): sphere(0.06, (s * 1.3 + x, -0.53, 4.23), dark, 6, 4)
        for k in range(3): cone(0.1, 0.5, (s * (1.0 + k * 0.25), 0.15, 4.45 + (0.1 if k == 1 else 0)), bone, verts=5, rot=(-0.2, s * (0.2 + k * 0.25), 0))
    rig.group('body')
    # pea: kolju, lõualuu, sarved, kroon
    sphere(0.62, (0, -0.05, 4.78), bone, 16, 12, scale=(1.0, 1.05, 1.0), smooth=True)
    box((0.72, 0.6, 0.4), (0, -0.2, 4.36), bone, bevel=0.1)
    for x in (-0.24, 0.24):
        sphere(0.2, (x, -0.56, 4.74), dark, 10, 7, scale=(1, 0.6, 1.15)); sphere(0.09, (x, -0.63, 4.74), eye, 8, 5)
        box((0.34, 0.1, 0.1), (x, -0.58, 4.98), bone, rot=(0, (0.4 if x > 0 else -0.4), 0), bevel=0.02)   # kulmukaar
    cone(0.09, 0.2, (0, -0.64, 4.5), dark, verts=3, rot=(math.pi, 0, 0))   # ninaauk
    for k in range(6): box((0.085, 0.06, 0.15), (-0.25 + k * 0.1, -0.5, 4.2), bone if k % 2 else bd)
    box((0.6, 0.5, 0.2), (0, -0.2, 4.0), bd, bevel=0.06)   # lõualuu
    for k in range(5): box((0.08, 0.06, 0.12), (-0.2 + k * 0.1, -0.44, 4.12), bone)
    for s in (-1, 1):
        sphere(0.14, (s * 0.52, -0.2, 4.55), bd, 6, 4, scale=(0.5, 1, 1))   # põsesarn
        pts = [(s * 0.5, 0.05, 5.0), (s * 0.95, 0.1, 5.15), (s * 1.2, 0.0, 5.5), (s * 1.12, -0.15, 5.85)]
        for i in range(len(pts) - 1): seg(pts[i], pts[i + 1], 0.13 - i * 0.03, bd, verts=7, r2=0.1 - i * 0.03)
    seg((0.15, -0.5, 5.2), (0.3, -0.35, 4.95), 0.012, dark, verts=4)   # pragu
    crown(5.22, 0.46, gem='#40ff60')
    rig.group('head', (0, 0, 5.35))
    # jalad: reieluu, põlv, sääreluud, jalalaba
    for s in (-1, 1):
        x = s * 0.45
        sphere(0.2, (x, 0, 1.95), bone, 8, 6)
        seg((x, 0, 1.95), (x, -0.08, 1.12), 0.11, bone, verts=7); sphere(0.19, (x, -0.1, 1.08), bd, 8, 6)
        seg((x - 0.07, -0.08, 1.05), (x - 0.05, 0.02, 0.25), 0.065, bone, verts=6); seg((x + 0.07, -0.08, 1.05), (x + 0.06, 0.02, 0.25), 0.055, bd, verts=6)
        box((0.36, 0.34, 0.3), (x, 0.02, 0.9), iron, bevel=0.05)   # põlvekaitse-rauad
        sphere(0.17, (x, 0.05, 0.2), bd, 8, 6)
        for k in range(3): seg((x, 0, 0.14), (x + (k - 1) * 0.16, -0.55, 0.07), 0.06, bone, verts=5, r2=0.035)
        rig.group('legL' if s > 0 else 'legR', (x, 0, 1.95))
    # parem käsi: kahekäemõõk
    sh = (-1.2, 0, 3.95)
    seg(sh, (-1.45, 0.05, 3.0), 0.11, bone, verts=7); sphere(0.17, (-1.45, 0.05, 2.98), bd, 8, 6)
    seg((-1.5, 0.03, 2.95), (-1.52, -0.45, 2.3), 0.07, bone, verts=6); seg((-1.4, 0.03, 2.95), (-1.44, -0.45, 2.3), 0.06, bd, verts=6)
    box((0.3, 0.3, 0.34), (-1.48, -0.25, 2.62), iron, bevel=0.05)
    sphere(0.16, (-1.48, -0.52, 2.22), bone, 8, 6)
    for k in range(4): seg((-1.6 + k * 0.08, -0.55, 2.2), (-1.6 + k * 0.08, -0.72, 2.08), 0.035, bone, verts=4)
    sw = M('#d4dbe6', rough=0.35, metallic=0.35); hx, hy = -1.48, -0.66
    cyl(0.06, 0.7, (hx, hy, 2.1), M('#3a2414'), verts=8); sphere(0.12, (hx, hy, 1.72), gold, 8, 6)
    box((0.95, 0.12, 0.14), (hx, hy, 2.5), gold, bevel=0.03)
    for s in (-1, 1): cone(0.09, 0.25, (hx + s * 0.55, hy, 2.5), gold, verts=5, rot=(0, s * math.pi / 2, 0))
    sphere(0.12, (hx, hy - 0.05, 2.5), M('#40ff60', emissive='#40ff60', strength=1.5), 8, 5)
    poly([(-0.2, 0), (0.2, 0), (0.24, 2.3), (0, 2.9), (-0.24, 2.3)], 0.06, (hx, hy + 0.03, 2.56), sw, rot=(math.pi / 2, 0, 0))
    box((0.05, 0.08, 2.2), (hx, hy, 3.7), M('#9aa2b0', rough=0.4, metallic=0.4))   # verenõva
    for (dx, z) in [(0.2, 3.4), (-0.22, 4.3)]: cone(0.08, 0.14, (hx + dx, hy, z), dark, verts=3, rot=(0, math.pi / 2 if dx > 0 else -math.pi / 2, 0))   # täkked
    rig.group('armR', sh)
    # vasak käsi: ette sirutatud, peos roheline leek
    sh2 = (1.2, 0, 3.95)
    seg(sh2, (1.45, -0.1, 3.05), 0.11, bone, verts=7); sphere(0.17, (1.45, -0.1, 3.03), bd, 8, 6)
    seg((1.5, -0.12, 3.0), (1.42, -0.8, 3.25), 0.07, bone, verts=6); seg((1.4, -0.12, 3.0), (1.34, -0.8, 3.2), 0.06, bd, verts=6)
    sphere(0.16, (1.38, -0.88, 3.28), bone, 8, 6)
    for k in range(4):
        a = k / 4 * math.pi * 2; seg((1.38, -0.88, 3.3), (1.38 + math.cos(a) * 0.22, -0.9 + math.sin(a) * 0.22, 3.55), 0.035, bone, verts=4)
    cone(0.2, 0.6, (1.38, -0.9, 3.8), M('#70ff60', emissive='#40ff50', strength=2.5), verts=7); cone(0.1, 0.38, (1.38, -0.9, 3.72), M('#f0fff0', emissive='#c0ffc0', strength=3.0), verts=6)
    rig.group('armL', sh2)
    # ümber tiirlevad koljud
    for k in range(3):
        a = k / 3 * math.pi * 2 + 0.5; x, y = math.cos(a) * 2.0, math.sin(a) * 2.0; z = 2.6 + k * 0.5
        sphere(0.2, (x, y, z), bone, 8, 6); box((0.14, 0.12, 0.1), (x, y, z - 0.17), bd)
        for d in (-0.07, 0.07): sphere(0.045, (x + math.cos(a) * 0.17 - math.sin(a) * d, y + math.sin(a) * 0.17 + math.cos(a) * d, z + 0.02), eye, 5, 4)
        cone(0.12, 0.35, (x - math.cos(a) * 0.05, y - math.sin(a) * 0.05, z - 0.38), M('#70ff60', emissive='#40ff50', strength=1.6), verts=5, rot=(math.pi, 0, 0))
    rig.group('spin', (0, 0, 3.0))
    return export_rig('b_kuningas', rig, nose='-Y')

def build_boss():
    for f in (b_robot, b_siga, b_alien, b_kraken, b_volur, b_kuningas): f()
