"""Areeni esemete (props) Blender-toolkit MÖLLile. bpy moodulina: python3 blender/props.py piraat|volur|all
Iga ese = üks GLB models/opt/<key>.glb (origin maas keskel, Z üles Blenderis → glTF Y üles).
Stiil: low-poly lamedad tahud, kerged faasid, natuke müra – sama keel nagu KayKit + lapse kangelased."""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix, noise
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'models', 'opt')
PARTS = []
MATS = {}
def M(hexs, rough=0.85, metallic=0.0, emissive=None, strength=0.0, name=None):
    k = (hexs, rough, metallic, emissive, strength)
    if k in MATS: return MATS[k]
    m = C.material(name or ('m_' + hexs.lstrip('#')), C.rgb(hexs), rough=rough, metallic=metallic, emissive=C.rgb(emissive) if emissive else None, emit_strength=strength)
    MATS[k] = m; return m
def reset():
    C.reset(); PARTS.clear(); MATS.clear()
def _fin(o, name, mat, smooth=False, bevel=0.0, segs=1):
    o.name = name
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    if bevel > 0:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = segs; md.limit_method = 'ANGLE'; md.angle_limit = math.radians(50)
        bpy.ops.object.modifier_apply(modifier='bev')
    o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = smooth
    PARTS.append(o); return o
def box(size, loc, mat, rot=(0, 0, 0), bevel=0.0, name='box', smooth=False):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size
    return _fin(o, name, mat, smooth, bevel)
def cyl(r, depth, loc, mat, verts=10, rot=(0, 0, 0), r2=None, smooth=False, name='cyl', bevel=0.0):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=(r if r2 is None else r2), depth=depth, location=loc, rotation=rot); o = bpy.context.object
    return _fin(o, name, mat, smooth, bevel)
def cone(r, depth, loc, mat, verts=8, rot=(0, 0, 0), name='cone'):
    return cyl(r, depth, loc, mat, verts, rot, r2=0.0, name=name)
def sphere(r, loc, mat, seg=12, rings=8, scale=(1, 1, 1), rot=(0, 0, 0), smooth=False, name='sph'):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, radius=r, location=loc, rotation=rot); o = bpy.context.object; o.scale = scale
    return _fin(o, name, mat, smooth)
def ico(r, loc, mat, sub=2, scale=(1, 1, 1), amp=0.0, freq=1.0, seed=0.0, name='ico', smooth=False):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc); o = bpy.context.object; o.scale = scale
    if amp > 0:
        for v in o.data.vertices:
            n = noise.noise(Vector((v.co.x * freq + seed, v.co.y * freq + seed * 0.7, v.co.z * freq + seed * 1.3)))
            v.co += v.co.normalized() * (n * amp)
    return _fin(o, name, mat, smooth)
def torus(R, r, loc, mat, rot=(0, 0, 0), seg=16, rseg=6, name='tor'):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=seg, minor_segments=rseg, location=loc, rotation=rot); o = bpy.context.object
    return _fin(o, name, mat, False)
def lathe(profile, segs, loc, mat, smooth=False, name='lathe', twist=0.0):
    """profile: [(r,z),...] alt üles; pöörab ümber Z."""
    bm = bmesh.new(); rings = []
    for (r, z) in profile:
        ring = []
        for i in range(segs):
            a = i / segs * math.pi * 2 + twist * z
            ring.append(bm.verts.new((math.cos(a) * r, math.sin(a) * r, z)))
        rings.append(ring)
    for k in range(len(rings) - 1):
        a, b = rings[k], rings[k + 1]
        for i in range(segs):
            j = (i + 1) % segs
            try: bm.faces.new((a[i], a[j], b[j], b[i]))
            except ValueError: pass
    if profile[0][0] > 1e-4:
        try: bm.faces.new(list(reversed(rings[0])))
        except ValueError: pass
    if profile[-1][0] > 1e-4:
        try: bm.faces.new(rings[-1])
        except ValueError: pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = loc
    return _fin(o, name, mat, smooth)
def poly(points, thick, loc, mat, rot=(0, 0, 0), name='poly', bevel=0.0):
    """2D hulknurk XY tasandil ekstrudeeritud Z suunas (thick)."""
    bm = bmesh.new(); vs = [bm.verts.new((x, y, 0)) for (x, y) in points]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f]); up = [g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, 0, thick), verts=up)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    return _fin(o, name, mat, False, bevel)
def seg(a, b, r, mat, verts=7, r2=None, name='seg'):
    a, b = Vector(a), Vector(b); d = b - a; L = d.length
    rot = d.to_track_quat('Z', 'Y').to_euler()
    return cyl(r, L, (a + b) / 2, mat, verts, rot, r2=r2, name=name)
def jitter(o, amp, seed=0):
    random.seed(seed)
    for v in o.data.vertices: v.co += Vector((random.uniform(-amp, amp), random.uniform(-amp, amp), random.uniform(-amp, amp)))
def rot_z(o, a): o.rotation_euler.z = a
def export(key):
    for o in PARTS:
        if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
    bpy.ops.object.select_all(action='DESELECT')
    for o in PARTS: o.select_set(True)
    bpy.context.view_layer.objects.active = PARTS[0]
    bpy.ops.object.join(); root = bpy.context.object; root.name = key
    bpy.ops.object.select_all(action='SELECT')
    os.makedirs(OUT, exist_ok=True); path = os.path.join(OUT, key + '.glb')
    kw = dict(filepath=path, export_format='GLB', export_animations=False, export_apply=True, export_yup=True, export_skins=False, export_morph=False, export_image_format='NONE')
    try: bpy.ops.export_scene.gltf(**kw)
    except TypeError:
        kw.pop('export_image_format', None); bpy.ops.export_scene.gltf(**kw)
    tris = sum(len(p.vertices) - 2 for p in root.data.polygons)
    print(f'GLB {key}: {round(os.path.getsize(path)/1024)} kB, {tris} tri')
    return path

# ================================================================ PIRAADISAAR
WOOD = '#8a5a2b'; WOOD_D = '#5a3a1c'; WOOD_L = '#b07a3a'; ROPE = '#d8c090'; IRON = '#4a4e58'; GOLD = '#e0b64a'
def p_palm():
    reset(); random.seed(3)
    trunk = M('#8a6a3a'); leaf = M('#3f9a3a'); leaf2 = M('#2f8a2a'); coco = M('#6a4a2a')
    pts = []; x = 0.0; y = 0.0
    for i in range(9):
        z = i * 0.7; x = 0.16 * i * i * 0.06; pts.append(Vector((x, 0, z)))
    for i in range(len(pts) - 1):
        seg(pts[i], pts[i + 1], 0.28 - i * 0.02, trunk, verts=8, r2=0.26 - i * 0.02)
        ring = cyl(0.31 - i * 0.02, 0.12, pts[i] + Vector((0, 0, 0.1)), trunk, verts=8)
    top = pts[-1]
    for k in range(9):
        a = k / 9 * math.pi * 2 + random.uniform(-0.2, 0.2); tilt = random.uniform(-0.15, 0.25)
        L = 2.6; w = 0.5
        outline = [(0, -0.08), (L * 0.3, -w * 0.9), (L * 0.6, -w), (L * 0.9, -w * 0.6), (L, 0), (L * 0.9, w * 0.6), (L * 0.6, w), (L * 0.3, w * 0.9), (0, 0.08)]
        # sakid
        sh = []
        for i, (px, py) in enumerate(outline):
            sh.append((px, py))
        o = poly(sh, 0.05, top + Vector((0, 0, -0.05)), leaf if k % 2 else leaf2, rot=(0, 0, 0), name='frond')
        # painuta: pööra ümber Y (langeb alla) ja siis Z (suund)
        bpy.context.view_layer.objects.active = o
        me = o.data
        for v in me.vertices:
            t = max(0, v.co.x) / L
            v.co.z -= t * t * 1.6 + tilt * t
        o.rotation_euler = (0.3 * (1 if k % 2 else -1), 0, a)
        bpy.ops.object.transform_apply(rotation=True)
        # keskrood
        bpy.ops.object.select_all(action='DESELECT')
    for k in range(4):
        a = k / 4 * math.pi * 2
        sphere(0.2, top + Vector((math.cos(a) * 0.3, math.sin(a) * 0.3, -0.3)), coco, 8, 6)
    return export('p_palm')

def p_palisade():
    reset(); random.seed(5)
    wood = M(WOOD); dark = M(WOOD_D); rope = M(ROPE)
    xs = [-1.5, -0.75, 0, 0.75, 1.5]
    for i, x in enumerate(xs):
        h = 3.6 + random.uniform(0, 0.8); r = 0.36
        o = cyl(r, h, (x, 0, h / 2), wood, verts=9, name='log'); jitter(o, 0.02, i)
        cone(r, 0.5, (x, 0, h + 0.25), dark, verts=9)
        if i % 2 == 0: sphere(0.08, (x + r * 0.9, -0.1, h * 0.4), dark, 6, 4)
    for z in (1.1, 2.6):
        box((3.9, 0.12, 0.14), (0, -0.42, z), rope)
        for x in xs: torus(0.42, 0.06, (x, 0, z), rope, seg=12, rseg=5)
    # tugipost taga
    b = box((0.18, 0.18, 2.6), (0.4, 0.9, 1.3), dark, rot=(0.6, 0, 0))
    return export('p_palisade')

def p_rock():
    reset()
    rock = M('#6e6c66'); rock2 = M('#5a5852'); moss = M('#5a8a3a')
    ico(2.3, (0, 0, 1.4), rock, sub=2, scale=(1.15, 0.95, 0.8), amp=0.45, freq=1.3, seed=1)
    ico(1.3, (1.3, -0.6, 2.4), rock2, sub=2, scale=(1, 1, 0.9), amp=0.3, freq=1.6, seed=2)
    ico(0.9, (-1.4, 0.7, 2.6), rock2, sub=1, amp=0.25, freq=1.8, seed=3)
    ico(0.7, (-0.3, 0.2, 3.3), moss, sub=1, scale=(1.3, 1.1, 0.5), amp=0.15, freq=2, seed=4)
    ico(0.5, (1.2, -0.4, 3.35), moss, sub=1, scale=(1.2, 1, 0.5), amp=0.1, freq=2, seed=5)
    return export('p_rock')

def p_chest():
    reset()
    wood = M(WOOD); dark = M(WOOD_D); gold = M(GOLD, rough=0.35, metallic=0.7); iron = M(IRON, rough=0.5, metallic=0.4)
    box((1.6, 1.1, 0.9), (0, 0, 0.45), wood, bevel=0.03)
    for x in (-0.55, 0, 0.55): box((0.12, 1.14, 0.94), (x, 0, 0.45), iron)
    box((1.64, 0.12, 0.12), (0, 0.5, 0.9), dark)
    # kaas: poolsilinder, hing tagaserval (y=+0.55, z=0.9), avatud 110°
    def arc_mesh(name, w, r, n, mat, hinge, ang, inset=0.0):
        bm = bmesh.new(); rings = []
        for x in (-w / 2 + inset, w / 2 - inset):
            ring = [bm.verts.new((x, -r + (r - r * math.cos(a)) if False else (-r * math.cos(a)), r * math.sin(a))) for a in [i / n * math.pi for i in range(n + 1)]]
            rings.append(ring)
        for i in range(n):
            bm.faces.new((rings[0][i], rings[0][i + 1], rings[1][i + 1], rings[1][i]))
        bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[1])
        # põhi kinni
        bm.faces.new((rings[0][0], rings[1][0], rings[1][n], rings[0][n]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        R = Matrix.Rotation(ang, 4, 'X'); H = Vector(hinge)
        for v in bm.verts: v.co = R @ (v.co + Vector((0, r, 0)) - Vector((0, r, 0))) ; v.co = R @ (Vector((v.co.x, v.co.y - r, v.co.z))) + H if False else v.co
        me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
        # paiguta: kaare tagaserv (y=-r… ) – lihtsam: pöörame objekti tervikuna hinge ümber
        o.location = (0, 0, 0)
        bpy.context.view_layer.objects.active = o; o.data.materials.append(mat)
        for pgon in o.data.polygons: pgon.use_smooth = False
        PARTS.append(o)
        # pööra hinge ümber
        mw = Matrix.Translation(H) @ Matrix.Rotation(ang, 4, 'X') @ Matrix.Translation(Vector((0, -r, 0)))
        o.data.transform(mw)
        return o
    lid = arc_mesh('lid', 1.6, 0.56, 8, wood, (0, 0.55, 0.9), math.radians(-110))
    for x in (-0.55, 0, 0.55):
        arc_mesh('strap', 0.12, 0.6, 8, iron, (0, 0.55, 0.9), math.radians(-110)).location.x = x
    box((0.3, 0.2, 0.3), (0, -0.58, 0.55), gold); box((0.12, 0.06, 0.18), (0, -0.7, 0.5), dark)
    # mündikuhi
    random.seed(7)
    lathe([(0.7, 0.9), (0.55, 1.05), (0.3, 1.18), (0.05, 1.24)], 10, (0, 0, 0), gold)
    for i in range(14):
        c = cyl(0.11, 0.035, (random.uniform(-0.6, 0.6), random.uniform(-0.35, 0.35), 0.95 + random.uniform(0, 0.3)), gold, verts=8); c.rotation_euler = (random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), 0)
    sphere(0.14, (0.3, 0.1, 1.15), M('#ff4fa3', rough=0.3), 8, 6); sphere(0.12, (-0.35, -0.05, 1.12), M('#40e0ff', rough=0.3), 8, 6)
    return export('p_chest')

def p_barrel():
    reset()
    wood = M('#9a6a3a'); dark = M(WOOD_D); iron = M(IRON, rough=0.5, metallic=0.4)
    lathe([(0.42, 0), (0.5, 0.35), (0.55, 0.7), (0.5, 1.05), (0.42, 1.4)], 14, (0, 0, 0), wood)
    for z in (0.22, 0.62, 0.78, 1.18): torus(0.52 + (0.03 if abs(z - 0.7) < 0.1 else 0), 0.035, (0, 0, z), iron, seg=16, rseg=5)
    for k in range(14):
        a = k / 14 * math.pi * 2
        box((0.02, 0.06, 1.38), (math.cos(a) * 0.52, math.sin(a) * 0.52, 0.7), dark, rot=(0, 0, a))
    cyl(0.07, 0.08, (0.4, 0, 0.9), dark, verts=6, rot=(0, math.pi / 2, 0))
    return export('p_barrel')

def p_keg():
    reset()
    blk = M('#2a2a2e'); iron = M('#555a63', rough=0.5, metallic=0.4); bone = M('#f0f0e0')
    lathe([(0.4, 0), (0.48, 0.35), (0.52, 0.65), (0.48, 0.95), (0.4, 1.3)], 12, (0, 0, 0), blk)
    for z in (0.3, 1.0): torus(0.5, 0.035, (0, 0, z), iron, seg=14, rseg=5)
    sphere(0.16, (0, -0.5, 0.7), bone, 8, 6, scale=(1, 0.7, 1.1)); box((0.2, 0.06, 0.05), (0, -0.56, 0.5), bone, rot=(0, 0.6, 0)); box((0.2, 0.06, 0.05), (0, -0.56, 0.5), bone, rot=(0, -0.6, 0))
    for x in (-0.06, 0.06): box((0.04, 0.05, 0.05), (x, -0.62, 0.74), blk)
    cyl(0.06, 0.25, (0, 0, 1.4), iron, verts=6); cyl(0.02, 0.35, (0.1, 0, 1.6), M('#d8c090'), verts=4, rot=(0, 0.6, 0))
    return export('p_keg')

def p_torch():
    reset()
    bam = M('#c8a860'); bamd = M('#8a6a3a'); weave = M('#8a5a2b')
    cyl(0.09, 2.6, (0, 0, 1.3), bam, verts=7)
    for z in (0.5, 1.1, 1.7, 2.3): torus(0.1, 0.025, (0, 0, z), bamd, seg=8, rseg=4)
    lathe([(0.14, 2.55), (0.28, 2.75), (0.3, 3.05), (0.22, 3.2)], 10, (0, 0, 0), weave)
    for z in (2.7, 2.9, 3.1): torus(0.29 - abs(z - 2.95) * 0.3, 0.03, (0, 0, z), M('#d8c090'), seg=10, rseg=4)
    return export('p_torch')

def p_boat():
    reset()
    wood = M(WOOD); dark = M(WOOD_D); light = M(WOOD_L)
    # kere: pikk lathe, lamendatud
    prof = [(0.05, 0.05), (0.7, 0.25), (0.85, 0.55), (0.8, 0.85)]
    h = lathe(prof, 12, (0, 0, 0), wood); h.scale = (1.9, 1, 1); bpy.ops.object.transform_apply(scale=True)
    # sisemus tume (kaas)
    c = cyl(0.78, 0.06, (0, 0, 0.5), dark, verts=12); c.scale = (1.85, 1, 1); bpy.ops.object.transform_apply(scale=True)
    for x in (-0.7, 0.1, 0.9): box((0.25, 1.3, 0.08), (x, 0, 0.72), light)
    box((0.1, 0.12, 0.12), (1.62, 0, 0.9), dark)
    for s in (-1, 1):
        o = seg((0.3, s * 0.6, 0.8), (0.9, s * 1.5, 0.3), 0.04, light, verts=6); poly([(-0.08, -0.25), (0.08, -0.25), (0.1, 0.25), (-0.1, 0.25)], 0.03, (1.0, s * 1.6, 0.25), light, rot=(1.2, 0, s * 0.5))
    return export('p_boat')

def p_totem():
    reset()
    w1 = M('#a8542a'); w2 = M('#6a3a1a'); w3 = M('#d8a040'); teeth = M('#f0e6c0'); eye = M('#fff3a0', emissive='#fff3a0', strength=1.0); feather = M('#d82a2a'); f2 = M('#2a6ad8')
    cyl(0.36, 0.3, (0, 0, 0.15), w2, verts=8)
    for i, (mat, h) in enumerate([(w1, 0.9), (w3, 0.8), (w1, 0.9)]):
        z0 = 0.3 + i * 0.9
        box((0.8, 0.8, h), (0, 0, z0 + h / 2), mat, bevel=0.06)
        box((0.9, 0.2, 0.12), (0, -0.4, z0 + h * 0.75), w2)  # kulmud
        for x in (-0.2, 0.2): box((0.16, 0.1, 0.16), (x, -0.42, z0 + h * 0.6), eye)
        box((0.5, 0.14, 0.12), (0, -0.44, z0 + h * 0.3), w2)
        for k in range(4): box((0.07, 0.08, 0.1), (-0.18 + k * 0.12, -0.45, z0 + h * 0.36), teeth)
        box((0.2, 0.5, 0.14), (0, -0.5, z0 + h * 0.48), w2)  # nina
        for s in (-1, 1): box((0.35, 0.3, 0.5), (s * 0.55, 0, z0 + h / 2), mat)  # kõrvad/tiivad
    for k in range(5):
        a = -0.6 + k * 0.3
        o = box((0.14, 0.05, 0.9), (0, 0, 3.4), feather if k % 2 else f2, rot=(0, a, 0)); o.location = (math.sin(a) * 0.4, 0, 3.35 + math.cos(a) * 0.3)
    return export('p_totem')

def p_cannon():
    reset()
    iron = M('#2a2a30', rough=0.55, metallic=0.5); wood = M(WOOD); dark = M(WOOD_D); ball = M('#1a1a1a', rough=0.4, metallic=0.5)
    b = lathe([(0.22, 0), (0.24, 0.5), (0.27, 1.2), (0.3, 1.5), (0.34, 1.6), (0.3, 1.7)], 12, (0, 0, 0), iron, smooth=False)
    b.rotation_euler = (math.radians(-100), 0, 0); b.location = (0, 0.1, 0.75)
    torus(0.31, 0.04, (0, 0.6, 0.75), iron, rot=(math.radians(-100), 0, 0), seg=12, rseg=4)
    sphere(0.16, (0, -0.1, 0.72), iron, 8, 6)
    box((0.3, 1.5, 0.3), (-0.4, 0.3, 0.45), wood); box((0.3, 1.5, 0.3), (0.4, 0.3, 0.45), wood)
    box((1.0, 0.25, 0.3), (0, -0.3, 0.45), wood); box((1.0, 0.25, 0.25), (0, 0.9, 0.5), dark)
    for x in (-0.62, 0.62):
        cyl(0.32, 0.14, (x, 0.3, 0.32), dark, verts=10, rot=(0, math.pi / 2, 0)); cyl(0.1, 0.16, (x, 0.3, 0.32), iron, verts=6, rot=(0, math.pi / 2, 0))
    for (x, y, z) in [(0.9, -0.6, 0.16), (1.2, -0.6, 0.16), (1.05, -0.35, 0.16), (1.05, -0.5, 0.42)]: sphere(0.16, (x, y, z), ball, 8, 6)
    return export('p_cannon')

def p_bush():
    reset(); random.seed(11)
    g1 = M('#3f9a3a'); g2 = M('#2f8a2a'); g3 = M('#4aa848'); fl = M('#ff4fa3'); fl2 = M('#ffd23f')
    for i in range(6):
        ico(random.uniform(0.6, 0.95), (random.uniform(-0.8, 0.8), random.uniform(-0.8, 0.8), random.uniform(0.5, 1.0)), [g1, g2, g3][i % 3], sub=1, amp=0.12, freq=2.5, seed=i)
    for i in range(7):
        a = random.uniform(0, 6.28); L = random.uniform(0.9, 1.4)
        pts = [(0, -0.05), (L * 0.5, -0.28), (L, 0), (L * 0.5, 0.28), (0, 0.05)]
        o = poly(pts, 0.03, (math.cos(a) * 0.5, math.sin(a) * 0.5, random.uniform(0.6, 1.5)), g1 if i % 2 else g3, rot=(random.uniform(-0.3, 0.3), random.uniform(-0.9, -0.3), a))
    for i in range(4):
        a = random.uniform(0, 6.28); sphere(0.14, (math.cos(a) * 0.9, math.sin(a) * 0.9, random.uniform(0.9, 1.5)), fl if i % 2 else fl2, 8, 6)
    return export('p_bush')

def p_skullpost():
    reset()
    wood = M(WOOD_D); bone = M('#f0f0e0'); rope = M(ROPE)
    o = cyl(0.08, 2.4, (0, 0, 1.2), wood, verts=6); o.rotation_euler = (0.08, 0.05, 0)
    box((0.7, 0.08, 0.08), (0.1, 0, 2.05), wood)
    sphere(0.28, (0.1, 0, 2.55), bone, 10, 7, scale=(1, 0.9, 1.1)); box((0.34, 0.2, 0.2), (0.1, -0.18, 2.32), bone)
    for x in (-0.1, 0.1): sphere(0.08, (0.1 + x, -0.24, 2.6), M('#111111'), 6, 4)
    for k in range(4): box((0.05, 0.05, 0.08), (0.02 + k * 0.05, -0.28, 2.27), bone)
    torus(0.1, 0.03, (0.1, 0, 2.2), rope, seg=8, rseg=4)
    for s in (-1, 1): box((0.3, 0.03, 0.4), (0.1 + s * 0.4, 0, 1.9), M('#8a2a2a'), rot=(0, 0.3 * s, 0))
    return export('p_skullpost')

def p_ship():
    reset()
    wood = M(WOOD); dark = M(WOOD_D); sail = M('#efe6d0'); rope = M(ROPE); blk = M('#1a1a1a'); gold = M(GOLD, rough=0.4, metallic=0.6)
    # kere: lathe ümber Y? – teeme profiili ja skaleerime piki X
    h = lathe([(0.3, 0.2), (2.4, 1.2), (2.7, 2.6), (2.5, 3.6)], 14, (0, 0, 0), wood); h.scale = (3.2, 1, 1); bpy.ops.object.transform_apply(scale=True)
    box((15.5, 5.6, 0.5), (0, 0, 3.7), dark)
    for z in (1.4, 2.4): torus(2.75, 0.06, (0, 0, z), dark, seg=14, rseg=4).scale = (3.2, 1, 1)
    bpy.ops.object.transform_apply(scale=True)
    box((4, 4.8, 2.4), (-5, 0, 5.1), wood); box((4.3, 5.1, 0.3), (-5, 0, 6.4), dark)
    for x in (-6, -4.5): box((0.6, 0.06, 0.6), (x, -2.42, 5.2), M('#ffe3a0', emissive='#ffd070', strength=0.8))
    for mx, hgt in ((-1.5, 14), (3.5, 12)):
        cyl(0.22, hgt, (mx, 0, 3.9 + hgt / 2), dark, verts=7)
        for k, w in enumerate((5.2, 4.2)):
            z = 3.9 + hgt * (0.45 + k * 0.3)
            box((0.15, w + 0.4, 0.15), (mx, 0, z + 1.6), dark)
            s = poly([(-w / 2, 0), (w / 2, 0), (w / 2 * 0.95, -3), (-w / 2 * 0.95, -3)], 0.06, (mx + 0.35, 0, z + 1.5), sail, rot=(0, math.pi / 2, 0))
            for v in s.data.vertices: v.co.x += (v.co.y ** 2) * 0.0 + math.sin((v.co.z + 3) / 3 * math.pi) * 0.5
        torus(0.5, 0.12, (mx, 0, 3.9 + hgt * 0.9), dark, seg=10, rseg=4)
    box((1.4, 0.05, 0.9), (3.5, 0, 16.3), blk); sphere(0.2, (3.3, -0.05, 16.4), M('#f0f0e0'), 8, 6)
    for k in range(5): cyl(0.22, 0.9, (-4 + k * 2, -2.85, 2.9), blk, verts=8, rot=(math.pi / 2, 0, 0))
    seg((-7.5, 0, 3.9), (-9.5, 0, 6.5), 0.18, dark, verts=6); box((0.4, 1.2, 1.2), (7.6, 0, 3.4), dark)
    for k in range(6): seg((-1.5, 0, 17), (-1.5 + (k - 2.5) * 1.1, (k % 2 - 0.5) * 5.4, 4.2), 0.03, rope, verts=4)
    return export('p_ship')

def p_dock():
    reset()
    wood = M('#9a6a3a'); dark = M(WOOD_D); rope = M(ROPE)
    for k in range(6): box((3.9, 0.6, 0.12), (0, -1.75 + k * 0.7, 0.2), wood if k % 3 else M('#8a5a2b'))
    for x in (-1.6, 1.6):
        for y in (-1.6, 1.6): cyl(0.16, 1.0, (x, y, 0.4), dark, verts=7)
    cyl(0.18, 1.3, (1.7, 1.7, 0.6), dark, verts=7); torus(0.2, 0.04, (1.7, 1.7, 1.0), rope, seg=8, rseg=4)
    return export('p_dock')

def p_cave():
    reset()
    rock = M('#6e6c66'); rock2 = M('#5a5852'); moss = M('#5a8a3a'); blk = M('#050505')
    ico(2.2, (-1.6, 0.4, 1.5), rock, sub=2, scale=(1, 0.9, 1), amp=0.4, freq=1.4, seed=8)
    ico(2.2, (1.6, 0.4, 1.5), rock2, sub=2, scale=(1, 0.9, 1), amp=0.4, freq=1.4, seed=9)
    ico(1.8, (0, 0.6, 3.2), rock, sub=2, scale=(1.4, 0.9, 0.7), amp=0.3, freq=1.5, seed=10)
    box((2.0, 0.8, 2.6), (0, -1.5, 1.3), blk)
    ico(0.7, (0, 0.2, 4.2), moss, sub=1, scale=(1.4, 1.1, 0.5), amp=0.1, freq=2, seed=11)
    return export('p_cave')

def build_piraat():
    for f in (p_palm, p_palisade, p_rock, p_chest, p_barrel, p_keg, p_torch, p_boat, p_totem, p_cannon, p_bush, p_skullpost, p_ship, p_dock, p_cave): f()

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('piraat', 'all'): build_piraat()
    if which in ('volur', 'all'):
        import props_volur; props_volur.build_volur()
    if which in ('linn', 'all'):
        import props_linn; props_linn.build_linn()
    if which in ('farm', 'all'):
        import props_farm; props_farm.build_farm()
    if which in ('kosmos', 'all'):
        import props_kosmos; props_kosmos.build_kosmos()
    if which in ('turist', 'all'):
        import props_turist; props_turist.build_turist()
    if which[:3] == 'tr_':
        import props_turist; getattr(props_turist, which)()
    if which[:2] in ('p_', 'v_', 'c_', 'f_', 's_'):
        fn = globals().get(which)
        if fn is None:
            mod = {'v': 'props_volur', 'c': 'props_linn', 'f': 'props_farm', 's': 'props_kosmos'}[which[0]]
            fn = getattr(__import__(mod), which)
        fn()
