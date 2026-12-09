"""Low-poly 3D tõlgendused lapse joonistustest (KayKit stiilis, primitiividest) → GLB.
Käivita: python3 blender/lowpoly.py kild vikat kapi   (või all)
Iga osa: add_box/add_sphere/add_cyl/add_lathe(...)(nimi, ..., bone=luu) → osad liidetakse üheks meshiks, luud jäigad.
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix, noise
import common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = []

def _finish(o, name, mat, bone, smooth):
    o.name = name
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = smooth
    vg = o.vertex_groups.new(name=bone); vg.add([v.index for v in o.data.vertices], 1.0, 'REPLACE')
    if 'Col' not in o.data.color_attributes:
        ca = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        for c in ca.data: c.color = (1, 1, 1, 1)
    o.data.color_attributes.active_color = o.data.color_attributes['Col']
    PARTS.append(o)
    return o

def box_uv(o, scale=1.0, offset=True):
    """Kasti-projektsioon: iga tahk kaardistatakse domineeriva normaali telje järgi (maailmakoordinaadid × scale)."""
    me = o.data
    if not me.uv_layers: me.uv_layers.new(name='UVMap')
    uv = me.uv_layers[0].data
    for p in me.polygons:
        n = p.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        off = (0.37 * ax + (0.5 if n[ax] < 0 else 0.0)) if offset else 0.0
        for li in p.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            if ax == 0: u, v = co.y, co.z
            elif ax == 1: u, v = co.x, co.z
            else: u, v = co.x, co.y
            uv[li].uv = (u * scale + off, v * scale + off * 0.5)

def vcol_gradient(o, fn):
    """Värviatribuut punkti asukoha järgi: fn(co) -> (r,g,b) lineaarne."""
    ca = o.data.color_attributes['Col']
    for i, v in enumerate(o.data.vertices):
        r, g, b = fn(v.co); ca.data[i].color = (r, g, b, 1)

def displace(o, amp, freq, seed=0.0):
    """Nihuta tippe normaali suunas müraga (krobeline pind)."""
    me = o.data; me.calc_normals_split() if hasattr(me, 'calc_normals_split') else None
    for v in me.vertices:
        n = noise.noise(Vector((v.co.x * freq + seed, v.co.y * freq + seed * 0.7, v.co.z * freq)))
        v.co += v.normal * (n * amp)

def _bevel(o, width, segs):
    if width <= 0: return
    m = o.modifiers.new('bev', 'BEVEL'); m.width = width; m.segments = segs; m.limit_method = 'ANGLE'; m.angle_limit = math.radians(50)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier='bev')

def add_box(name, size, loc, mat, bone='spine', bevel=0.0, segs=2, rot=(0, 0, 0), smooth=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = Vector(size)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    _bevel(o, bevel, segs)
    return _finish(o, name, mat, bone, smooth if smooth is not None else bevel > 0.15)

def add_sphere(name, r, loc, mat, bone='spine', scale=(1, 1, 1), seg=14, rings=9, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, radius=r, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = Vector(scale)
    return _finish(o, name, mat, bone, True)

def add_cyl(name, r, depth, loc, mat, bone='spine', verts=10, rot=(0, 0, 0), r2=None, smooth=True):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    return _finish(o, name, mat, bone, smooth)

def add_cone(name, r, depth, loc, mat, bone='spine', verts=4, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=0, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    return _finish(o, name, mat, bone, False)

def add_crystal(name, r, h, loc, mat, bone='spine', rot=(0, 0, 0), sides=6, tip=0.2, squash=(1, 1)):
    """Tahuline kristall: kärbitud koonus, veidi lapik."""
    bpy.ops.mesh.primitive_cone_add(vertices=sides, radius1=r, radius2=r * tip, depth=h, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = (squash[0], squash[1], 1)
    return _finish(o, name, mat, bone, False)

def add_torus(name, R, r, loc, mat, bone='spine', rot=(0, 0, 0), seg=16, rseg=8):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=seg, minor_segments=rseg, location=loc, rotation=rot)
    o = bpy.context.object
    return _finish(o, name, mat, bone, True)

def add_segment(name, a, b, r, mat, bone='spine', verts=8, r2=None):
    """Silinder punktist a punkti b."""
    mid, ln = between(a, b)
    return add_cyl(name, r, ln, mid, mat, bone, verts=verts, rot=look_rot(a, b), r2=r2)

def add_poly_extrude(name, pts_xz, y0, thick, mat, bone='spine', thick_list=None):
    """Tasapinnaline polügon (x,z) → paks plaat (y-suunas). thick_list: paksus iga punkti kohta (nt tera – serv õhuke)."""
    bm = bmesh.new()
    ts = thick_list or [thick] * len(pts_xz)
    f = [bm.verts.new((x, y0 - t / 2, z)) for (x, z), t in zip(pts_xz, ts)]
    b = [bm.verts.new((x, y0 + t / 2, z)) for (x, z), t in zip(pts_xz, ts)]
    ff = bm.faces.new(f); fb = bm.faces.new(list(reversed(b)))
    n = len(f)
    for i in range(n):
        bm.faces.new([f[i], f[(i + 1) % n], b[(i + 1) % n], b[i]])
    bmesh.ops.triangulate(bm, faces=[ff, fb], quad_method='BEAUTY', ngon_method='EAR_CLIP')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    return _finish(o, name, mat, bone, False)

def add_lathe(name, profile, segs, mat, bone='spine', fold_n=0, fold_amp=0.0, hem_jag=0.0, loc=(0, 0, 0), smooth=False, cap_top=True, cap_bottom=True, seed=0):
    """Pöördkeha: profile = [(z, r), ...] alt üles. Voldid: r *= 1 + fold_amp*(alt suurem)*cos(fold_n*θ). hem_jag: alumise ringi sakid."""
    bm = bmesh.new(); rings = []
    n = len(profile)
    for i, (z, r) in enumerate(profile):
        ring = []
        for k in range(segs):
            th = 2 * math.pi * k / segs + (0.13 * seed)
            rr = r * (1 + (fold_amp * (1 - i / (n - 1)) * math.cos(fold_n * th) if fold_n else 0))
            zz = z + (hem_jag * (k % 2) if (i == 0 and hem_jag) else 0)
            ring.append(bm.verts.new((loc[0] + rr * math.cos(th), loc[1] + rr * math.sin(th), loc[2] + zz)))
        rings.append(ring)
    for i in range(n - 1):
        for k in range(segs):
            bm.faces.new([rings[i][k], rings[i][(k + 1) % segs], rings[i + 1][(k + 1) % segs], rings[i + 1][k]])
    if cap_top: bm.faces.new(list(reversed(rings[-1])))
    if cap_bottom: bm.faces.new(rings[0])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    uvl = bm.loops.layers.uv.new('UVMap'); zmin = profile[0][0]; zmax = profile[-1][0]
    for f in bm.faces:
        for l in f.loops:
            c = l.vert.co; th = math.atan2(c.y - loc[1], c.x - loc[0]) / (2 * math.pi) % 1.0
            l[uvl].uv = (th * 2.0, (c.z - loc[2] - zmin) / max(1e-6, zmax - zmin))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    return _finish(o, name, mat, bone, smooth)

def look_rot(frm, to):
    """Euler, mis pöörab Z-telje suunas frm→to (silindrite/koonuste jaoks)."""
    d = (Vector(to) - Vector(frm)).normalized()
    return d.to_track_quat('Z', 'Y').to_euler()

def between(frm, to):
    return ((Vector(frm) + Vector(to)) / 2, (Vector(to) - Vector(frm)).length)

def finish_character(name, prefix, bones, P, extra_soft=None):
    """Liida osad, seo armatuuriga, animatsioonid, eksport."""
    for o in PARTS: o.select_set(True)
    bpy.context.view_layer.objects.active = PARTS[0]
    bpy.ops.object.join()
    obj = bpy.context.object; obj.name = prefix + 'Body'
    obj.data.name = prefix + 'Mesh'
    PARTS.clear()
    arm = C.make_armature(name, bones)
    obj.parent = arm
    mod = obj.modifiers.new('Armature', 'ARMATURE'); mod.object = arm
    C.build_animations(arm, P)
    out = os.path.join(ROOT, 'models', 'opt', name + '.glb')
    C.export_glb(out)
    C.save_blend(os.path.join(ROOT, 'blender', 'out', name + '.blend'))
    print(name, 'tippe', len(obj.data.vertices), 'tahke', len(obj.data.polygons), 'materjale', len(obj.data.materials))

# ============================================================ KILD – pragunenud must geood-olend roosade kristallidega
def build_kild():
    C.reset(); random.seed(11)
    TEX = os.path.join(ROOT, 'blender', 'tex')
    rock_img = C.load_image(os.path.join(TEX, 'kild_rock.png')); rock_emit = C.load_image(os.path.join(TEX, 'kild_rock_emit.png'))
    rock = C.material('kild_rock', (1, 1, 1), rough=0.85, image=rock_img, emissive_image=rock_emit, emit_strength=0.40)
    black = C.material('kild_black', C.rgb('#1b1b20'), rough=0.9)
    crystal = C.material('kild_crystal', C.rgb('#e055be'), rough=0.28, emissive=C.rgb('#ff3fbf'), emit_strength=0.30)
    crystal2 = C.material('kild_crystal2', C.rgb('#ef7ecd'), rough=0.26, emissive=C.rgb('#ff5fc8'), emit_strength=0.22)   # pildil on tipud ROOSAD, mitte valged
    crystal3 = C.material('kild_crystal3', C.rgb('#a82a86'), rough=0.32, emissive=C.rgb('#c8248f'), emit_strength=0.25)
    eye = C.material('kild_eye', C.rgb('#f458c6'), rough=0.3, emissive=C.rgb('#ff5fd0'), emit_strength=1.35)
    eye_rim = C.material('kild_eyerim', C.rgb('#8e1c6c'), rough=0.5, emissive=C.rgb('#a02080'), emit_strength=0.3)
    dark = C.material('kild_dark', C.rgb('#0c0c0e'), rough=0.9)
    pinkw = C.material('kild_pinkw', C.rgb('#d98cc0'), rough=0.7)
    # ---- keha: KROBELINE NURGELINE RAHN, mitte sile kast ----
    # Kuup jagatakse tihedaks võrguks ja iga tipp nihutatakse mitmetasandilise müraga: suur müra annab
    # ebakorrapärase siluetiga rahnu, väiksem müra kivise krobeduse. Tasapinnaline varjutus teeb tahud teravaks.
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.15))
    body = bpy.context.object; body.scale = (1.5, 1.08, 1.5)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bm = bmesh.new(); bm.from_mesh(body.data)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=7, use_grid_fill=True)
    bm.to_mesh(body.data); bm.free()
    ctr = Vector((0, 0, 1.15)); zmin, zmax = 0.4, 1.9
    for v in body.data.vertices:
        t = max(0.0, min(1.0, (v.co.z - zmin) / (zmax - zmin)))
        v.co.x *= 1 + 0.13 * t; v.co.y *= 1 + 0.08 * t                         # ülevalt laiem nagu pildil
        d = v.co - ctr; n = d.normalized() if d.length > 1e-6 else Vector((0, 0, 1))
        pp = v.co * 1.5
        a = noise.noise(pp * 0.55) * 0.26 + noise.noise(pp) * 0.15 + noise.noise(pp * 2.6) * 0.07 + noise.noise(pp * 5.3) * 0.03
        v.co += n * a
        v.co += Vector((noise.noise(pp + Vector((7, 0, 0))), noise.noise(pp + Vector((0, 7, 0))), noise.noise(pp + Vector((0, 0, 7))))) * 0.045
        if v.co.z > zmax - 0.12: v.co.z += random.uniform(0.0, 0.16)            # sakiline murdunud ülaserv
    body.data.update()
    body.data.materials.append(rock)
    box_uv(body, 0.55)
    _finish(body, 'Kild_Body0', rock, 'spine', False)
    if len(body.data.materials) > 1: body.data.materials.pop(index=1)
    vcol_gradient(body, lambda co: (0.66 + 0.34 * min(1, max(0, (co.z - 0.4) / 1.5)),) * 3)   # alt tumedam
    # ---- silmad: hõõguvad roosad kalliskivid kivi sees (pildil pole valget rõngast ega pupilli) ----
    for sx in (-1, 1):
        tilt = sx * 0.28
        add_sphere('Kild_Socket', 0.29, (sx * 0.4, -0.5, 1.5), dark, 'spine', scale=(1, 0.3, 1.2), rot=(0, tilt, 0), seg=18, rings=12)
        add_sphere('Kild_EyeRim', 0.235, (sx * 0.4, -0.56, 1.5), eye_rim, 'spine', scale=(1, 0.3, 1.2), rot=(0, tilt, 0), seg=18, rings=12)
        add_sphere('Kild_Eye', 0.19, (sx * 0.4, -0.6, 1.5), eye, 'spine', scale=(1, 0.32, 1.2), rot=(0, tilt, 0), seg=18, rings=12)
    # suu: tume pragu tumedate hammastega (pildil tume vöönd, mitte valge rest)
    add_box('Kild_Mouth', (0.42, 0.07, 0.12), (0, -0.52, 1.12), dark, 'spine', bevel=0.02)
    for x in (-0.14, -0.05, 0.05, 0.14):
        add_box('Kild_Tooth', (0.04, 0.03, 0.085), (x, -0.555, 1.12), C.material('kild_tooth', C.rgb('#7a5068'), rough=0.8), 'spine')
    # ---- kristallid: roosad murdunud tipud piki ülaserva ----
    crown = [(-0.66, -0.2, 0.55, 0.22), (-0.5, 0.25, 0.42, 0.18), (-0.3, -0.35, 0.68, 0.25), (-0.15, 0.1, 0.86, 0.3), (0.05, -0.3, 0.5, 0.2), (0.12, 0.3, 0.6, 0.22),
             (0.32, -0.1, 0.95, 0.3), (0.5, 0.3, 0.46, 0.18), (0.62, -0.28, 0.6, 0.22), (0.72, 0.1, 0.4, 0.16), (-0.42, -0.05, 0.3, 0.14), (0.28, 0.12, 0.3, 0.14),
             (-0.72, 0.4, 0.28, 0.12), (0.7, -0.45, 0.26, 0.12), (0.0, 0.42, 0.36, 0.15), (-0.2, -0.5, 0.34, 0.14), (0.45, -0.45, 0.3, 0.13)]
    mats = [crystal, crystal2, crystal3, crystal, crystal2, crystal, crystal2, crystal3, crystal, crystal2, crystal3, crystal, crystal2, crystal, crystal3, crystal, crystal2]
    for i, (x, y, h, r) in enumerate(crown):
        tx, ty = random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5); h *= 0.66; r *= 1.12
        add_crystal('Kild_Crown', r, h, (x, y, 1.94 + h * 0.36), mats[i % len(mats)], 'head', rot=(ty, tx, random.uniform(0, 3)), sides=random.choice([4, 5, 6, 7]), tip=random.uniform(0.3, 0.7), squash=(1, random.uniform(0.6, 1.0)))
    # väiksed kristallid pragudel külgedel ja õlgadel
    for (x, y, z, h, r, rot) in [(-0.9, -0.1, 1.6, 0.34, 0.11, (0, -1.1, 0)), (0.92, 0.2, 1.4, 0.3, 0.1, (0.1, 1.15, 0)), (0.2, 0.6, 1.55, 0.36, 0.12, (-1.1, 0.1, 0)),
                                 (-0.4, 0.6, 1.1, 0.3, 0.1, (-1.2, -0.2, 0)), (-0.5, -0.6, 0.75, 0.26, 0.09, (1.2, 0, 0)), (0.62, -0.6, 1.0, 0.28, 0.1, (1.15, 0.2, 0)),
                                 (-0.95, 0.15, 1.05, 0.26, 0.09, (0, -1.2, 0)), (0.95, -0.2, 0.9, 0.24, 0.085, (0, 1.2, 0))]:
        add_crystal('Kild_Shard', r, h, (x, y, z), random.choice([crystal, crystal2, crystal3]), 'spine', rot=rot, sides=5)
    # ---- käed: tömbid kivirahnud küünistega (mitte peenikesed pulgad) ----
    for sx, side in ((-1, 'l'), (1, 'r')):
        a = (sx * 0.8, 0.0, 1.16); b = (sx * 1.16, 0.0, 0.76)
        add_segment('Kild_Arm', a, b, 0.24, black, 'arm_' + side, verts=6, r2=0.14)
        add_sphere('Kild_Fist', 0.19, (sx * 1.16, 0.0, 0.74), black, 'arm_' + side, seg=10, rings=7)
        for k in (-1, 0, 1):
            add_cone('Kild_Claw', 0.045, 0.19, (sx * 1.18, k * 0.11, 0.62), pinkw, 'arm_' + side, verts=4, rot=(0, sx * -0.35, 0))
    # ---- jalad: krobelised tumedad klotsid, tumedad varbad ----
    for sx, side in ((-1, 'l'), (1, 'r')):
        leg = add_box('Kild_Leg', (0.44, 0.46, 0.46), (sx * 0.44, 0.0, 0.23), black, 'leg_' + side, bevel=0.05)
        for v in leg.data.vertices:
            v.co += Vector((noise.noise(v.co * 3.1), noise.noise(v.co * 3.1 + Vector((3, 0, 0))), noise.noise(v.co * 3.1 + Vector((0, 3, 0))))) * 0.035
        leg.data.update()
        for k in (-1, 0, 1):
            add_box('Kild_Toe', (0.1, 0.11, 0.1), (sx * 0.44 + k * 0.13, -0.26, 0.06), black, 'leg_' + side, bevel=0.02)
    bones = [dict(name='root', head=(0, 0, 0), tail=(0, 0, 0.42)), dict(name='spine', head=(0, 0, 0.42), tail=(0, 0, 1.9), parent='root'),
             dict(name='head', head=(0, 0, 1.9), tail=(0, 0, 2.5), parent='spine'),
             dict(name='arm_l', head=(-0.8, 0, 1.16), tail=(-1.16, 0, 0.76), parent='spine'), dict(name='arm_r', head=(0.8, 0, 1.16), tail=(1.16, 0, 0.76), parent='spine'),
             dict(name='leg_l', head=(-0.44, 0, 0.46), tail=(-0.44, 0, 0), parent='root'), dict(name='leg_r', head=(0.44, 0, 0.46), tail=(0.44, 0, 0), parent='root')]
    finish_character('kild', 'Kild_', bones, {'paper': False, 'bounce': 0.12, 'raise': 1.6, 'lean': 0.1})

# ============================================================ VIKAT – vikatiga luukere
def build_vikat():
    C.reset(); random.seed(5)
    TEX = os.path.join(ROOT, 'blender', 'tex')
    cloth_img = C.load_image(os.path.join(TEX, 'vikat_cloth.png')); bone_img = C.load_image(os.path.join(TEX, 'vikat_bone.png')); wood_img = C.load_image(os.path.join(TEX, 'vikat_wood.png'))
    robe_m = C.material('vikat_robe', (1, 1, 1), rough=0.95, image=cloth_img)
    hood_m = C.material('vikat_hood', (0.8, 0.8, 0.85), rough=0.95, image=cloth_img); hood_m.use_backface_culling = False
    dark_cloth = C.material('vikat_darkcloth', C.rgb('#1d1d22'), rough=0.95)
    inner_m = C.material('vikat_inner', C.rgb('#08080a'), rough=1.0)
    bone_m = C.material('vikat_bone', (1, 1, 1), rough=0.7, image=bone_img)
    bone_p = C.material('vikat_bonep', C.rgb('#ece6d8'), rough=0.7)
    dark = C.material('vikat_dark', C.rgb('#0e0e10'), rough=0.9)
    gold = C.material('vikat_gold', C.rgb('#e8b53a'), rough=0.3, metallic=0.5)
    gold2 = C.material('vikat_gold2', C.rgb('#7d5810'), rough=0.5, metallic=0.6)
    ruby = C.material('vikat_ruby', C.rgb('#d0202a'), rough=0.25, emissive=C.rgb('#ff2030'), emit_strength=0.5)
    wood = C.material('vikat_wood', (1, 1, 1), rough=0.85, image=wood_img)
    wood2 = C.material('vikat_wood2', C.rgb('#3f2914'), rough=0.9)
    steel = C.material('vikat_steel', C.rgb('#9aa3b2'), rough=0.38, metallic=0.25)   # pildil on tera hall, mitte valge
    steel2 = C.material('vikat_steel2', C.rgb('#cdd4de'), rough=0.3, metallic=0.2)
    rope = C.material('vikat_rope', C.rgb('#8a5a2b'), rough=0.9)
    amber = C.material('vikat_amber', C.rgb('#c98327'), rough=0.35, emissive=C.rgb('#8a4f10'), emit_strength=0.25)
    # ---- CHIBI proportsioonid: pea+kapuuts on hiiglaslik, kere väike (nagu lapse pildil) ----
    # rüü: väike kellukas, sakiline rebenenud äär
    add_lathe('Vikat_Robe', [(0.04, 0.80), (0.26, 0.74), (0.54, 0.63), (0.80, 0.52), (1.02, 0.44)], 26, robe_m, 'spine', fold_n=10, fold_amp=0.09, hem_jag=0.24)
    # kapuuts + ÕLAKEEP ÜHE massina: pöördkeha õlgadelt üle pea, eest näoava, seest õõnes.
    # Varem olid kapuutsil kaks eraldi koonust, mis lugesid kassikõrvadena – nüüd on üks pehme tipp taga.
    ctrl = [(0.98, 0.99), (1.20, 0.92), (1.46, 0.87), (1.72, 0.85), (1.96, 0.82), (2.18, 0.74), (2.38, 0.62), (2.54, 0.46), (2.66, 0.27)]
    prof = []                                        # interpoleeri tihedamaks, et näoava serv tuleks ümar ja sile
    for i in range(len(ctrl) - 1):
        for j in range(3):
            t = j / 3.0
            prof.append((ctrl[i][0] * (1 - t) + ctrl[i + 1][0] * t, ctrl[i][1] * (1 - t) + ctrl[i + 1][1] * t))
    prof.append(ctrl[-1])
    segs = 38
    bm = bmesh.new(); rings = []
    for i, (z, r) in enumerate(prof):
        ring = []
        for k in range(segs):
            th = 2 * math.pi * k / segs
            rr = r * (1 + 0.055 * (1 - i / (len(prof) - 1)) * math.cos(9 * th))      # riidevoldid
            zz = z + (0.17 * (k % 2) if i == 0 else 0)                                # rebenenud alumine äär
            ring.append(bm.verts.new((rr * math.cos(th), 0.08 + rr * math.sin(th), zz)))
        rings.append(ring)
    for i in range(len(prof) - 1):
        for k in range(segs):
            bm.faces.new([rings[i][k], rings[i][(k + 1) % segs], rings[i + 1][(k + 1) % segs], rings[i + 1][k]])
    bm.faces.new(list(reversed(rings[-1])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    uvl = bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:
        for l in f.loops:
            c = l.vert.co
            l[uvl].uv = (math.atan2(c.y - 0.08, c.x) / (2 * math.pi) % 1.0 * 2.0, (c.z - 0.9) / 1.9)
    HC = Vector((0, 0.10, 1.93)); fwd = Vector((0, -1, 0.3)).normalized(); cosmax = math.cos(math.radians(55))
    kill = []
    for f in bm.faces:
        c = f.calc_center_median()
        if c.z < 1.34: continue                       # keepi ei lõika
        d = c - HC
        if d.length > 1e-6 and d.normalized().dot(fwd) > cosmax: kill.append(f)
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    me = bpy.data.meshes.new('Vikat_Hood'); bm.to_mesh(me); bm.free()
    hood = bpy.data.objects.new('Vikat_Hood', me); bpy.context.collection.objects.link(hood)
    bpy.context.view_layer.objects.active = hood
    for v in me.vertices:                                   # üks pehme tipp taha-üles
        t = max(0.0, (v.co.z - 2.02) / 0.75) ** 1.4
        v.co.y += 0.46 * t; v.co.z += 0.20 * t
    m = hood.modifiers.new('sol', 'SOLIDIFY'); m.thickness = 0.075; m.offset = -1
    bpy.ops.object.modifier_apply(modifier='sol')
    _finish(hood, 'Vikat_Hood', hood_m, 'spine', True)
    add_sphere('Vikat_HoodInner', 0.6, (0, 0.2, 1.9), inner_m, 'spine', scale=(1, 0.95, 1.0), seg=20, rings=13)
    # köisvöö + rippuv köieots
    add_torus('Vikat_Belt', 0.52, 0.045, (0, 0, 0.86), rope, 'spine', seg=22, rseg=6)
    add_sphere('Vikat_Knot', 0.075, (0.38, -0.36, 0.85), rope, 'spine', seg=8, rings=5)
    add_segment('Vikat_RopeEnd', (0.4, -0.36, 0.83), (0.54, -0.32, 0.48), 0.037, rope, 'spine', verts=6)
    add_sphere('Vikat_RopeTip', 0.05, (0.55, -0.31, 0.46), wood2, 'spine', seg=8, rings=5)
    # ---- kolp: SUUR, pildi järgi kurb nägu suurte tumedate silmakoobastega ----
    add_sphere('Vikat_Skull', 0.6, (0, -0.16, 1.9), bone_m, 'spine', scale=(1, 0.92, 1.06), seg=28, rings=18)
    add_sphere('Vikat_Jaw', 0.43, (0, -0.24, 1.5), bone_m, 'spine', scale=(1, 0.8, 0.56), seg=20, rings=11)
    for sx in (-1, 1):
        add_sphere('Vikat_EyeSocket', 0.26, (sx * 0.24, -0.56, 1.98), dark, 'spine', scale=(1, 0.46, 1.1), seg=18, rings=12, rot=(0, sx * -0.2, 0))
        add_box('Vikat_Brow', (0.33, 0.11, 0.08), (sx * 0.26, -0.6, 2.22), bone_p, 'spine', bevel=0.025, rot=(0, sx * 0.26, 0))
        add_sphere('Vikat_Cheek', 0.13, (sx * 0.45, -0.36, 1.6), bone_p, 'spine', seg=10, rings=7)
        add_sphere('Vikat_Temple', 0.11, (sx * 0.5, -0.12, 2.0), bone_p, 'spine', seg=10, rings=7)
    add_cone('Vikat_Nose', 0.075, 0.14, (0, -0.7, 1.74), dark, 'spine', verts=3, rot=(math.radians(-90), 0, 0))
    add_sphere('Vikat_NoseL', 0.052, (-0.058, -0.69, 1.78), dark, 'spine', seg=8, rings=5)
    add_sphere('Vikat_NoseR', 0.052, (0.058, -0.69, 1.78), dark, 'spine', seg=8, rings=5)
    add_box('Vikat_Gum', (0.46, 0.06, 0.1), (0, -0.56, 1.48), dark, 'spine', bevel=0.02)
    for i in range(8):
        a = -0.62 + i * 0.178
        add_box('Vikat_Tooth', (0.05, 0.05, 0.088), (0.26 * math.sin(a), -0.6 + 0.08 * (1 - math.cos(a)), 1.48), bone_p, 'spine', rot=(0, a, 0))
    # nöör + medaljon rinnal (pildil selgelt näha)
    for sx in (-1, 1):
        add_segment('Vikat_Cord', (sx * 0.22, -0.36, 1.08), (0, -0.47, 0.92), 0.015, wood2, 'spine', verts=5)
    add_sphere('Vikat_MedalLoop', 0.035, (0, -0.47, 0.92), gold, 'spine', seg=8, rings=5)
    add_torus('Vikat_Medal', 0.165, 0.042, (0, -0.5, 0.76), gold2, 'spine', rot=(math.radians(90), 0, 0), seg=20, rseg=9)
    add_cyl('Vikat_MedalDisc', 0.15, 0.035, (0, -0.5, 0.76), amber, 'spine', verts=20, rot=(math.radians(90), 0, 0))
    add_sphere('Vikat_MedalGem', 0.05, (0, -0.53, 0.76), gold2, 'spine', scale=(1,0.5,1), seg=10, rings=6)
    # käised + kondised käed (lühikesed tömbid, nagu pildil)
    for sx, side in ((-1, 'l'), (1, 'r')):
        a = (sx * 0.38, -0.05, 1.06); b = (sx * 0.72, -0.14, 0.9)
        add_segment('Vikat_Sleeve', a, b, 0.115, hood_m, 'arm_' + side, verts=8, r2=0.15)
        add_sphere('Vikat_Hand', 0.08, (sx * 0.75, -0.16, 0.88), bone_p, 'arm_' + side, seg=8, rings=5)
        for k in (-1, 0, 1):
            add_segment('Vikat_Finger', (sx * 0.75 + k * 0.042, -0.16, 0.88), (sx * 0.76 + k * 0.065, -0.29, 0.77), 0.019, bone_p, 'arm_' + side, verts=5)
    # ---- vikat: pikem vars ja pikem, elegantsem kaar; hall tera nagu pildil ----
    a, b = (-0.82, -0.14, 0.06), (-0.62, -0.14, 3.05)
    add_segment('Vikat_Shaft', a, b, 0.045, wood, 'weapon', verts=8)
    for t in (0.3, 0.37):
        pp = Vector(a).lerp(Vector(b), t)
        add_segment('Vikat_Grip', pp - Vector((0, 0, 0.055)), pp + Vector((0, 0, 0.055)), 0.058, wood2, 'weapon', verts=8)
    add_segment('Vikat_Ferrule', Vector(a).lerp(Vector(b), 0.95), Vector(b), 0.068, gold, 'weapon', verts=8)
    add_sphere('Vikat_Cap', 0.06, a, gold2, 'weapon', seg=8, rings=5)
    blade = [(-0.62, 2.94), (-0.9, 3.14), (-1.34, 3.16), (-1.82, 2.98), (-2.24, 2.62), (-2.52, 2.06),
             (-2.2, 2.3), (-1.8, 2.62), (-1.36, 2.84), (-0.94, 2.9), (-0.62, 2.82)]
    thick = [0.075, 0.075, 0.07, 0.06, 0.045, 0.018, 0.012, 0.012, 0.016, 0.035, 0.075]
    add_poly_extrude('Vikat_Blade', blade, -0.14, 0.05, steel, 'weapon', thick_list=thick)
    add_poly_extrude('Vikat_BladeEdge', [(-2.52, 2.06), (-2.24, 2.62), (-1.82, 2.98), (-1.34, 3.16), (-1.3, 3.1), (-1.8, 2.9), (-2.18, 2.54), (-2.46, 2.04)], -0.14, 0.055, steel2, 'weapon')
    add_sphere('Vikat_Ornament', 0.115, (-0.66, -0.14, 2.98), gold, 'weapon', scale=(1.3, 0.8, 1), seg=12, rings=8)
    add_cone('Vikat_Prong', 0.05, 0.17, (-0.58, -0.14, 3.13), gold, 'weapon', verts=5, rot=(0, 0.3, 0))
    add_sphere('Vikat_Ruby', 0.048, (-0.68, -0.22, 3.0), ruby, 'weapon', seg=8, rings=5)
    add_sphere('Vikat_Ruby2', 0.032, (-0.84, -0.19, 3.06), ruby, 'weapon', seg=8, rings=5)
    add_sphere('Vikat_Ruby3', 0.03, (-0.57, -0.2, 2.92), ruby, 'weapon', seg=8, rings=5)
    bones = [dict(name='root', head=(0, 0, 0), tail=(0, 0, 0.5)), dict(name='spine', head=(0, 0, 0.5), tail=(0, 0, 1.3), parent='root'),
             dict(name='head', head=(0, 0, 1.3), tail=(0, 0, 2.4), parent='spine'),
             dict(name='arm_l', head=(-0.38, -0.05, 1.06), tail=(-0.75, -0.16, 0.88), parent='spine'), dict(name='arm_r', head=(0.38, -0.05, 1.06), tail=(0.75, -0.16, 0.88), parent='spine'),
             dict(name='weapon', head=(-0.78, -0.14, 0.9), tail=(-0.62, -0.14, 3.05), parent='arm_l'),
             dict(name='leg_l', head=(-0.28, 0, 0.36), tail=(-0.28, 0, 0), parent='root'), dict(name='leg_r', head=(0.28, 0, 0.36), tail=(0.28, 0, 0), parent='root')]
    finish_character('vikat', 'Vikat_', bones, {'paper': False, 'bounce': 0.08, 'raise': 1.1, 'lean': 0.1, 'weapon': True, 'weapon_arm': 'arm_l'})

# ============================================================ KAPI – kapibaara (üks ümar pirnjas kogu, pea sulab kehasse, pisikesed jalad keha all)
def build_kapi():
    C.reset(); random.seed(3)
    TEX = os.path.join(ROOT, 'blender', 'tex')
    fur_img = C.load_image(os.path.join(TEX, 'kapi_fur.png'))
    fur = C.material('kapi_fur', (1, 1, 1), rough=0.9, image=fur_img)
    fur_p = C.material('kapi_furp', C.rgb('#cc7344'), rough=0.9)
    fur2 = C.material('kapi_fur2', C.rgb('#b05e34'), rough=0.9)
    fur3 = C.material('kapi_fur3', C.rgb('#da8a58'), rough=0.9)
    belly_m = C.material('kapi_belly', C.rgb('#ead59f'), rough=0.9)
    belly2 = C.material('kapi_belly2', C.rgb('#f4e6bd'), rough=0.9)
    dark = C.material('kapi_dark', C.rgb('#2b1c13'), rough=0.9)
    leg_m = C.material('kapi_leg', C.rgb('#4b2f1d'), rough=0.9)
    ear_m = C.material('kapi_ear', C.rgb('#6d3f21'), rough=0.9)
    white = C.material('kapi_white', C.rgb('#ffffff'), rough=0.5)
    # --- keha + pea + koon ÜHE ühtse massina ---
    # Metapallid sulanduvad üksteisesse, nii et koon kasvab kehast sujuvalt välja (varem olid keha ja
    # koon kaks eraldi kasti, mis nägi välja nagu "kaks kasti"). Joonistusel on kõik üks ümar mass.
    bpy.ops.object.metaball_add(type='BALL', location=(0, 0, 0))
    mb = bpy.context.object
    mb.data.resolution = 0.075; mb.data.render_resolution = 0.075
    els = mb.data.elements
    els[0].co = (0, 0.22, 0.00); els[0].radius = 1.32          # tagakeha – kõige jämedam
    def mel(co, r):
        e = els.new(type='BALL'); e.co = co; e.radius = r; return e
    mel((0, -0.34, 0.06), 1.22)     # keskkeha
    mel((0, -0.58, -0.42), 0.96)    # rind / kõhualune ette
    mel((0, -0.80, 0.46), 0.82)     # pea – väiksem kui keha, läheb sujuvalt üle
    mel((0, -1.26, 0.24), 0.62)     # koon: lühike ja NÜRI plokk, mitte pikk teravik
    mel((0, -1.44, 0.16), 0.50)     # koonu ots – jääb tömbiks
    bpy.ops.object.convert(target='MESH')
    body = bpy.context.object
    n0 = len(body.data.polygons)
    dec = body.modifiers.new('dec', 'DECIMATE'); dec.ratio = min(1.0, 2300.0 / max(1, n0))
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.modifier_apply(modifier='dec')
    # normaliseeri: kindel kõrgus, seisab põrandal, x-telg veidi kitsam kui pikkus
    vs = [v.co.copy() for v in body.data.vertices]
    mnz = min(v.z for v in vs); mxz = max(v.z for v in vs)
    mnx = min(v.x for v in vs); mxx = max(v.x for v in vs)
    mny = min(v.y for v in vs); mxy = max(v.y for v in vs)
    k = 1.66 / (mxz - mnz); cx = (mnx + mxx) / 2; cy = (mny + mxy) / 2
    for v in body.data.vertices:
        v.co.x = (v.co.x - cx) * k * 0.95
        v.co.y = (v.co.y - cy) * k
        v.co.z = (v.co.z - mnz) * k + 0.08
    # lapik alus: joonistusel on kõhualune peaaegu sirge horisontaalne joon ja loom istub madalal.
    # Ilma selleta kerkib ümar tagakeha üles ja tagakäpad jäävad õhku rippuma.
    FLOOR = 0.11
    for v in body.data.vertices:
        w = max(0.0, min(1.0, (0.80 - v.co.z) / 0.80)) ** 0.85
        v.co.z = v.co.z * (1 - w * 0.66) + FLOOR * (w * 0.66)
    mnz2 = min(v.co.z for v in body.data.vertices)
    for v in body.data.vertices: v.co.z += FLOOR - mnz2
    body.data.update()
    box_uv(body, 0.9)
    _finish(body, 'Kapi_Body0', fur, 'spine', True)
    vcol_gradient(body, lambda co: tuple(0.82 + 0.18 * (1 - min(1, max(0, (co.y + 0.75) / 1.5))) * (0.85 + 0.15 * (1 - min(1, max(0, (co.z - 0.1) / 1.6)))) for _ in range(3)))
    # ankrud lõpliku geomeetria järgi: koonu ots ja pea ülaosa
    vv = [v.co.copy() for v in body.data.vertices]
    tip = min(vv, key=lambda c: c.y)                                   # koonu kõige eesmine punkt
    topz = max(c.z for c in vv)
    headz = max(c.z for c in vv if c.y < tip.y + 0.55)                 # pea/koonu piirkonna ülaserv
    # nina, ninasõõrmed, suu, vurrutäpid – väikesed pinnale istuvad detailid koonu otsas
    add_sphere('Kapi_Nose', 0.15, (0, tip.y + 0.08, tip.z + 0.14), dark, 'spine', scale=(1.0, 0.55, 0.62), seg=12, rings=8)
    for sx in (-1, 1):
        add_sphere('Kapi_Nostril', 0.035, (sx * 0.062, tip.y + 0.02, tip.z + 0.15), dark, 'spine', seg=8, rings=5)
        for kk in range(3):
            add_sphere('Kapi_Whisker', 0.022, (sx * 0.19, tip.y + 0.12, tip.z + 0.02 - kk * 0.07), dark, 'spine', seg=6, rings=4)
    add_box('Kapi_Mouth', (0.045, 0.06, 0.13), (0, tip.y + 0.09, tip.z - 0.06), dark, 'spine')
    add_box('Kapi_Mouth2', (0.2, 0.06, 0.035), (0, tip.y + 0.11, tip.z - 0.15), dark, 'spine')
    # silmad: unised tumedad mandlid pea ülaosas, kerge läige
    for sx in (-1, 1):
        add_sphere('Kapi_Eye', 0.135, (sx * 0.35, tip.y + 0.7, headz - 0.22), dark, 'spine', scale=(1.15, 0.5, 0.95), seg=12, rings=8, rot=(0, sx * 0.15, 0))
        add_sphere('Kapi_Glint', 0.033, (sx * 0.31, tip.y + 0.63, headz - 0.18), white, 'spine', seg=6, rings=4)
        # kõrvad: väikesed ümarad, pea ülaservale, osaliselt massi sisse
        add_sphere('Kapi_Ear', 0.16, (sx * 0.34, tip.y + 1.02, headz - 0.02), ear_m, 'spine', scale=(0.75, 1.0, 1.0), seg=12, rings=8)
        add_sphere('Kapi_EarIn', 0.08, (sx * 0.34, tip.y + 0.97, headz + 0.01), dark, 'spine', scale=(0.5, 0.9, 0.9), seg=8, rings=6)
    # kõht: hele laik, mis hoiab vastu keha pinda
    add_sphere('Kapi_Belly', 0.5, (0, -0.42, 0.46), belly_m, 'spine', scale=(0.82, 0.34, 0.95), seg=20, rings=12)
    add_sphere('Kapi_Belly2', 0.33, (0, -0.46, 0.47), belly2, 'spine', scale=(0.82, 0.34, 0.95), seg=16, rings=10)
    # käpad: ainult pisikesed tumedad nukid keha all – joonistusel jalgu praktiliselt ei paista.
    # Iga käpp istutatakse keha TEGELIKU alaserva järgi (selle (x,y) kohal), nii et ta puudutab maad ega ripu õhus.
    def under(px, py, rad=0.34):
        zs = [c.z for c in vv if abs(c.x - px) < rad and abs(c.y - py) < rad]
        return min(zs) if zs else 0.12
    for sx, side in ((-1, 'l'), (1, 'r')):
        for nm, px, py, bn, rr in (('Kapi_PawF', sx * 0.30, -0.52, 'arm_' + side, 0.17), ('Kapi_PawB', sx * 0.33, 0.44, 'leg_' + side, 0.18)):
            zt = under(px, py)                       # keha alaserv selles kohas
            hz = rr * 0.42                           # käpa poolkõrgus
            add_sphere(nm, rr, (px, py, min(zt + hz * 0.45, hz * 1.15)), leg_m, bn, scale=(1, 1.12, 0.42), seg=10, rings=6)
    bones = [dict(name='root', head=(0, 0, 0), tail=(0, 0, 0.3)), dict(name='spine', head=(0, 0, 0.3), tail=(0, 0, 1.45), parent='root'),
             dict(name='head', head=(0, -0.25, 1.45), tail=(0, -0.7, 1.75), parent='spine'),
             dict(name='arm_l', head=(-0.3, -0.5, 0.3), tail=(-0.3, -0.5, 0), parent='spine'), dict(name='arm_r', head=(0.3, -0.5, 0.3), tail=(0.3, -0.5, 0), parent='spine'),
             dict(name='leg_l', head=(-0.33, 0.42, 0.3), tail=(-0.33, 0.42, 0), parent='root'), dict(name='leg_r', head=(0.33, 0.42, 0.3), tail=(0.33, 0.42, 0), parent='root')]
    finish_character('kapi', 'Kapi_', bones, {'paper': False, 'bounce': 0.14, 'raise': 1.0, 'lean': 0.08})

BUILDERS = {'kild': build_kild, 'vikat': build_vikat, 'kapi': build_kapi}
if __name__ == '__main__':
    which = sys.argv[1:] or ['all']
    for nm in (BUILDERS if which == ['all'] else which):
        BUILDERS[nm]()
