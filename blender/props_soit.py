"""Sõidukid MÖLLile (nina ehitatakse +X suunas, eksport pöörab glTF +Z poole).
Osad: body, wheel_* (telg X, pöörleb), seat (tühi – sõitja jalgade koht), glow/flame/bubbles/wing* (efektiosad)."""
import bpy, bmesh, math, random
from mathutils import Vector
from props import *
from props import _fin
from props_kit import Rig, export_rig, wheel
from props_linn import _prof, GLASS, _lights, _bumper

def arc_boxes(cx, cz, R, a0, a1, n, y, w, t, mat):
    """Kaarekujuline riba (porilaud) XZ-tasandil."""
    for k in range(n):
        a = a0 + (a1 - a0) * (k + 0.5) / n; L = R * (a1 - a0) / n * 1.08
        box((L, w, t), (cx + math.cos(a) * R, y, cz + math.sin(a) * R), mat, rot=(0, -(a - math.pi / 2), 0))

def checker(x0, x1, y, z, h, n):
    blk = M('#15171c'); wht = M('#f4f4f0'); dx = (x1 - x0) / n
    for k in range(n):
        for r in range(2):
            box((dx, 0.02, h / 2), (x0 + dx * (k + 0.5), y, z + h / 4 + r * h / 2 - h / 2), blk if (k + r) % 2 else wht)

# ------------------------------------------------------------------ LINN: lahtine takso
def r_takso():
    reset(); rig = Rig()
    body = M('#f2c11a', rough=0.32, metallic=0.2); bd = M('#9a7808', rough=0.4); blk = M('#15171c'); chrome = M('#d0d4dc', rough=0.25, metallic=0.85)
    seat = M('#7a2a22', rough=0.8); dark = M('#23262e')
    W = 1.78; yh = W / 2
    _prof([(-2.0, 0.36), (-2.0, 0.8), (2.0, 0.8), (2.0, 0.36)], W, -yh, body, bevel=0.06)          # alumine kere
    _prof([(0.75, 0.78), (0.75, 1.08), (1.3, 1.06), (1.9, 0.98), (2.02, 0.84), (2.02, 0.78)], W - 0.02, -yh + 0.01, body, bevel=0.06)   # kapott
    _prof([(-2.02, 0.78), (-2.02, 0.98), (-1.6, 1.06), (-1.05, 1.08), (-1.05, 0.78)], W - 0.02, -yh + 0.01, body, bevel=0.06)          # pagasiruum
    for y in (-yh + 0.07, yh - 0.07):   # uksed
        box((1.8, 0.14, 0.3), (-0.15, y, 0.93), body, bevel=0.04)
        box((1.8, 0.16, 0.05), (-0.15, y, 1.08), chrome)
        box((0.02, 0.15, 0.26), (-0.12, y, 0.93), bd)
        box((0.2, 0.05, 0.04), (0.25, y + (0.08 if y > 0 else -0.08), 1.0), chrome)
    box((1.8, W - 0.3, 0.08), (-0.15, 0, 0.62), dark)   # põrand
    for y in (-yh + 0.01, yh - 0.01): checker(-1.9, 1.9, y + (0.01 if y > 0 else -0.01), 0.72, 0.14, 19)
    # istmed
    box((0.55, W - 0.36, 0.16), (0.05, 0, 0.74), seat, bevel=0.04); box((0.14, W - 0.36, 0.5), (-0.24, 0, 0.98), seat, bevel=0.05)
    box((0.5, W - 0.36, 0.16), (-0.75, 0, 0.74), seat, bevel=0.04); box((0.14, W - 0.36, 0.46), (-0.98, 0, 0.98), seat, bevel=0.05)
    for k in range(4): box((0.15, 0.01, 0.42), (-0.17, -0.5 + k * 0.33, 0.98), M('#5a1a14'))   # õmblused
    # armatuur + rool
    box((0.3, W - 0.3, 0.2), (0.62, 0, 1.0), dark, bevel=0.04); box((0.04, 0.5, 0.08), (0.48, 0.3, 1.06), M('#9fe0ff', emissive='#9fe0ff', strength=0.6))
    seg((0.62, 0, 0.98), (0.4, 0, 1.18), 0.03, blk)
    torus(0.17, 0.03, (0.38, 0, 1.2), blk, rot=(0, math.radians(60), 0), seg=16, rseg=5)
    box((0.06, 0.3, 0.03), (0.38, 0, 1.2), blk, rot=(0, math.radians(60), 0))
    # tuuleklaas raamiga
    box((0.05, W - 0.2, 0.42), (0.86, 0, 1.3), GLASS(), rot=(0, math.radians(-28), 0))
    for y in (-yh + 0.1, yh - 0.1): box((0.06, 0.06, 0.48), (0.86, y, 1.3), chrome, rot=(0, math.radians(-28), 0))
    box((0.06, W - 0.14, 0.05), (0.97, 0, 1.51), chrome, rot=(0, math.radians(-28), 0))
    box((0.1, 0.2, 0.1), (0.8, 0, 1.46), blk)   # tahavaatepeegel
    for y in (-yh, yh):
        sy = 1 if y > 0 else -1
        box((0.16, 0.24, 0.12), (0.8, y + sy * 0.12, 1.15), body, bevel=0.03); box((0.02, 0.2, 0.1), (0.72, y + sy * 0.12, 1.15), M('#c8d8e8', rough=0.1, metallic=0.6))
    # turvakaar + valgustatud TAKSO-silt
    for y in (-0.72, 0.72): seg((-1.2, y, 1.0), (-1.2, y, 1.7), 0.05, chrome)
    seg((-1.2, -0.72, 1.7), (-1.2, 0.72, 1.7), 0.05, chrome)
    box((0.3, 1.0, 0.3), (-1.2, 0, 1.92), M('#fff6c0', emissive='#ffe070', strength=1.0), bevel=0.05)
    for k in range(5): box((0.32, 0.1, 0.14), (-1.2, -0.32 + k * 0.16, 1.92), blk)
    box((0.34, 1.04, 0.05), (-1.2, 0, 1.76), blk)
    # rattakoopad, tuled, kaitserauad, iluvõre
    for x in (-1.3, 1.3):
        for y in (-yh, yh): cyl(0.5, 0.1, (x, y * 1.01, 0.44), bd, verts=18, rot=(math.pi / 2, 0, 0))
    _lights(2.03, -2.03, 0.72, ys=(-0.62, 0.62))
    _bumper(2.06, 1.84, z=0.48); _bumper(-2.06, 1.84, z=0.48)
    for k in range(5): box((0.03, 1.0, 0.025), (2.03, 0, 0.5 + k * 0.05), chrome)
    cyl(0.05, 0.25, (-2.05, -0.6, 0.38), chrome, verts=8, rot=(0, math.pi / 2, 0))
    box((3.8, W - 0.3, 0.2), (0, 0, 0.32), blk)
    rig.group('body')
    rig.empty('seat', (-0.35, 0, 0.66))
    for (x, y) in [(1.3, 0.83), (1.3, -0.83), (-1.3, 0.83), (-1.3, -0.83)]:
        wheel(x, y, 0.42, 0.32, rim='#d0d4dc'); rig.group('wheel_%s%s' % ('F' if x > 0 else 'R', 'L' if y > 0 else 'R'), (x, y, 0.42))
    return export_rig('r_takso', rig)

# ------------------------------------------------------------------ FARM: traktor
def r_traktor():
    reset(); rig = Rig()
    red = M('#d83a2a', rough=0.45, metallic=0.15); rd = M('#8a2016'); blk = M('#1a1a1a'); steel = M('#8a8f9c', rough=0.4, metallic=0.6); yel = M('#f2c11a'); mud = M('#5a3e22')
    # raam + mootor
    box((2.6, 0.7, 0.35), (0.2, 0, 0.62), M('#2a2d34'))
    _prof([(0.05, 0.75), (0.05, 1.35), (1.25, 1.3), (1.55, 1.15), (1.6, 0.75)], 0.82, -0.41, red, bevel=0.06)
    for k in range(6): box((0.02, 0.84, 0.04), (0.3 + k * 0.18, 0, 1.32 - k * 0.01), rd)   # õhuavad
    for y in (-0.42, 0.42):
        for k in range(5): box((0.5, 0.02, 0.03), (0.75, y, 0.88 + k * 0.08), rd)
    box((0.06, 0.66, 0.38), (1.62, 0, 0.95), M('#2a2d34'))
    for k in range(6): box((0.04, 0.6, 0.025), (1.65, 0, 0.8 + k * 0.06), steel)
    for y in (-0.28, 0.28): cyl(0.09, 0.06, (1.64, y, 1.2), M('#fff4c0', emissive='#fff0a0', strength=1.0), verts=10, rot=(0, math.pi / 2, 0)); cyl(0.11, 0.05, (1.62, y, 1.2), steel, verts=10, rot=(0, math.pi / 2, 0))
    box((0.3, 0.2, 0.06), (1.4, 0, 1.33), yel); box((0.05, 0.6, 0.12), (1.55, 0, 1.0), yel)
    seg((0.75, 0.22, 1.3), (0.75, 0.22, 2.05), 0.06, M('#2a2a2a', rough=0.5, metallic=0.5))   # korsten
    cyl(0.08, 0.06, (0.75, 0.22, 2.07), steel, verts=8); box((0.18, 0.18, 0.02), (0.8, 0.22, 2.12), steel, rot=(0, 0.4, 0))
    seg((0.0, 0, 1.0), (-0.25, 0, 1.45), 0.04, blk)   # roolisammas
    torus(0.18, 0.03, (-0.28, 0, 1.48), blk, rot=(0, math.radians(55), 0), seg=14, rseg=5)
    # iste
    seg((-0.7, 0, 0.75), (-0.7, 0, 1.0), 0.05, steel)
    box((0.45, 0.48, 0.08), (-0.72, 0, 1.04), M('#2a2a2a'), bevel=0.03); box((0.08, 0.48, 0.42), (-0.96, 0, 1.25), M('#2a2a2a'), bevel=0.03)
    for k in range(4): box((0.09, 0.4, 0.015), (-0.92, 0, 1.1 + k * 0.08), M('#3a3a3a'))
    # porilauad tagaratastel
    for y in (-0.88, 0.88):
        arc_boxes(-0.9, 0.78, 0.92, 0.0, math.pi, 10, y, 0.5, 0.05, red)
        box((0.6, 0.2, 0.05), (-0.9, y * 0.82, 1.1), red)
    # turvaraam + vilkur
    for y in (-0.6, 0.6): seg((-1.2, y, 0.8), (-1.2, y, 2.1), 0.05, M('#2a2a2a'))
    seg((-1.2, -0.6, 2.1), (-1.2, 0.6, 2.1), 0.05, M('#2a2a2a'))
    cyl(0.1, 0.12, (-1.2, 0, 2.2), M('#ff9020', emissive='#ff8010', strength=1.0), verts=10); cyl(0.11, 0.03, (-1.2, 0, 2.14), blk, verts=10)
    # haakekonks + heinapall
    box((0.3, 0.3, 0.1), (-1.5, 0, 0.55), steel); cyl(0.06, 0.2, (-1.6, 0, 0.6), steel, verts=8)
    box((0.5, 0.9, 0.5), (-1.55, 0, 1.0), M('#e0c060', rough=0.95), bevel=0.04)
    for y in (-0.2, 0.2): box((0.52, 0.03, 0.52), (-1.55, y, 1.0), M('#b09030'))
    for k in range(8): box((0.04, 0.02, 0.12), (-1.55 + random.uniform(-0.22, 0.22), random.uniform(-0.4, 0.4), 1.27), M('#e8d070'))
    box((0.3, 0.2, 0.2), (0.35, 0.5, 0.75), yel, bevel=0.02)   # tööriistakast
    rig.group('body')
    rig.empty('seat', (-0.7, 0, 1.0))
    for y in (-0.88, 0.88):
        wheel(-0.9, y, 0.78, 0.46, tire='#1a1a1a', rim='#f2c11a', spokes=6, tread=20); rig.group('wheel_R' + ('L' if y > 0 else 'R'), (-0.9, y, 0.78))
    for y in (-0.62, 0.62):
        wheel(1.15, y, 0.42, 0.26, rim='#f2c11a', spokes=5, tread=12); rig.group('wheel_F' + ('L' if y > 0 else 'R'), (1.15, y, 0.42))
    return export_rig('r_traktor', rig)

# ------------------------------------------------------------------ KOSMOS: hõljuk
def r_kapsel():
    reset(); rig = Rig()
    wht = M('#e8ecf2', rough=0.35, metallic=0.3); gry = M('#5a6070', rough=0.4, metallic=0.6); org = M('#ff7a20', rough=0.4); dark = M('#1c1f28'); cy = M('#40e0ff', emissive='#40e0ff', strength=1.6)
    sphere(1.0, (0, 0, 0.75), wht, seg=20, rings=12, scale=(1.75, 0.72, 0.42))
    sphere(1.0, (0.1, 0, 0.62), gry, seg=20, rings=10, scale=(1.65, 0.68, 0.3))
    box((1.0, 0.9, 0.3), (-0.35, 0, 1.02), dark, bevel=0.08)            # kokpit
    box((0.6, 0.6, 0.14), (-0.3, 0, 1.0), M('#3a3f50'), bevel=0.05)
    box((0.14, 0.6, 0.5), (-0.72, 0, 1.25), M('#3a3f50'), bevel=0.05)    # seljatugi
    for y in (-0.73, 0.73): box((3.0, 0.04, 0.08), (0.1, y * 0.95, 0.82), org)   # külgtriip
    box((0.05, 0.9, 0.5), (0.45, 0, 1.25), GLASS(), rot=(0, math.radians(-38), 0))   # tuuleklaas
    box((0.3, 0.5, 0.12), (0.2, 0, 1.12), dark); box((0.12, 0.3, 0.02), (0.18, 0, 1.19), M('#80ff90', emissive='#80ff90', strength=0.8))
    for y in (-0.15, 0.15): seg((0.0, y, 1.1), (-0.1, y, 1.32), 0.025, gry)
    seg((-0.1, -0.2, 1.32), (-0.1, 0.2, 1.32), 0.03, dark)   # juhtraud
    # mootorikorpused + tiivad
    for y in (-0.82, 0.82):
        cyl(0.24, 1.6, (-0.4, y, 0.78), wht, verts=14, rot=(0, math.pi / 2, 0)); cyl(0.26, 0.2, (-1.2, y, 0.78), gry, verts=14, rot=(0, math.pi / 2, 0))
        cone(0.24, 0.4, (0.6, y, 0.78), wht, verts=14, rot=(0, math.pi / 2, 0))
        cyl(0.2, 0.06, (-1.32, y, 0.78), cy, verts=14, rot=(0, math.pi / 2, 0))
        poly([(-1.3, 0), (-0.7, 0), (-1.0, 0.45), (-1.4, 0.45)], 0.05, (0, y + (0.02 if y > 0 else -0.07), 0.95), org, rot=(math.pi / 2, 0, 0))
    poly([(-1.5, 0), (-0.9, 0), (-1.3, 0.7), (-1.6, 0.7)], 0.06, (0, 0.03, 1.0), wht, rot=(math.pi / 2, 0, 0))   # sabauim
    seg((-1.3, 0, 1.7), (-1.3, 0, 2.1), 0.015, gry)
    for x in (1.2, 0.8): sphere(0.05, (x, 0, 1.0 if x > 1 else 1.05), M('#ff3040', emissive='#ff2030', strength=1.0), 8, 5)
    cyl(0.16, 0.05, (1.72, 0, 0.75), M('#fff4c0', emissive='#fff0a0', strength=1.2), verts=12, rot=(0, math.pi / 2, 0))
    rig.group('body')
    sphere(0.07, (-1.3, 0, 2.12), M('#ff3040', emissive='#ff2030', strength=2.0), 8, 5); rig.group('blink', (-1.3, 0, 2.12))
    for (x, y) in [(0.9, 0.45), (0.9, -0.45), (-0.9, 0.5), (-0.9, -0.5)]:
        cyl(0.26, 0.08, (x, y, 0.3), gry, verts=14); cyl(0.2, 0.04, (x, y, 0.25), cy, verts=14)
    rig.group('glow')
    torus(1.0, 0.045, (0, 0, 0.18), cy, seg=28, rseg=5); rig.group('spin', (0, 0, 0.18))
    rig.empty('seat', (-0.3, 0, 1.06))
    return export_rig('r_kapsel', rig)

# ------------------------------------------------------------------ PIRAAT: ratastega paat
def _hull(L, Wd, deck, keel, n=14, m=5, mat=None, mat2=None):
    """Paadi kere: lõiked piki X-i, poolellips teki servast kiiluni."""
    bm = bmesh.new(); rows = []
    for i in range(n + 1):
        t = i / n; x = -L / 2 + L * t
        w = Wd / 2 * max(0.06, math.sin(math.pi * (0.12 + 0.8 * t)) ** 0.7 if t < 0.92 else 0.06 + (1 - t) * 0.8)
        zt = deck + 0.35 * max(0, t - 0.75) ** 1.5 * 4 + 0.25 * max(0, 0.15 - t) * 4
        row = []
        for j in range(2 * m + 1):
            a = math.pi * j / (2 * m)
            row.append(bm.verts.new((x, -math.cos(a) * w, zt - math.sin(a) * (zt - keel))))
        rows.append(row)
    for i in range(n):
        for j in range(2 * m):
            f = bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1])); f.material_index = (j // 2) % 2
    bm.faces.new(rows[0]); bm.faces.new(list(reversed(rows[-1])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('hull'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o)
    _fin(o, 'hull', mat); o.data.materials.append(mat2); return o

def r_paat():
    reset(); rig = Rig()
    wood = M('#8a5a2b'); wd = M('#5a3a1c'); wl = M('#b07a3a'); rope = M('#d8c090'); iron = M('#3a3e48', rough=0.5, metallic=0.5); gold = M('#e0b64a', rough=0.35, metallic=0.7); red = M('#c03028'); sail = M('#efe6d0', rough=0.95); blk = M('#1a1a1a')
    _hull(3.6, 1.5, 1.05, 0.38, mat=wood, mat2=wd)
    box((2.9, 1.2, 0.06), (-0.1, 0, 0.98), wl)   # tekk
    for k in range(9): box((0.02, 1.2, 0.065), (-1.4 + k * 0.33, 0, 0.98), wd)
    for y in (-0.66, 0.66):   # reelingud
        for k in range(8): seg((-1.4 + k * 0.38, y * (0.95 if abs(-1.4 + k * 0.38) < 1.0 else 0.7), 1.0), (-1.4 + k * 0.38, y * (0.95 if abs(-1.4 + k * 0.38) < 1.0 else 0.7), 1.25), 0.025, wd, verts=5)
        box((2.8, 0.06, 0.05), (-0.1, y * 0.93, 1.26), wl)
        box((3.0, 0.03, 0.08), (0.0, y * 1.01, 0.72), red)   # punane triip
        for k in range(3): cyl(0.07, 0.04, (-0.8 + k * 0.6, y * 1.03, 0.85), iron, verts=8, rot=(math.pi / 2, 0, 0))
    # vöör: nupp + kuju
    seg((1.75, 0, 1.15), (2.25, 0, 1.45), 0.05, wd)
    sphere(0.12, (1.8, 0, 1.35), gold, 10, 6)
    # mast + puri
    seg((0.25, 0, 1.0), (0.25, 0, 3.3), 0.07, wd, verts=8)
    seg((0.25, -0.9, 2.95), (0.25, 0.9, 2.95), 0.04, wd); seg((0.25, -0.75, 1.65), (0.25, 0.75, 1.65), 0.035, wd)
    bm = bmesh.new(); vs = []
    for i in range(5):
        row = []
        for j in range(4):
            v = i / 4; u = j / 3; z = 2.9 - v * 1.2; y = -0.85 + u * 1.7; x = 0.28 + math.sin(u * math.pi) * (0.25 + v * 0.1)
            row.append(bm.verts.new((x, y, z)))
        vs.append(row)
    for i in range(4):
        for j in range(3): bm.faces.new((vs[i][j], vs[i][j + 1], vs[i + 1][j + 1], vs[i + 1][j]))
    me = bpy.data.meshes.new('sail'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('sail', me); bpy.context.collection.objects.link(o); _fin(o, 'sail', sail)
    sphere(0.28, (0.62, 0, 2.3), M('#f4f0e6'), 10, 6, scale=(0.12, 1, 1)); box((0.04, 0.22, 0.1), (0.63, 0, 2.12), M('#f4f0e6'))
    for y in (-0.1, 0.1): sphere(0.07, (0.66, y, 2.33), blk, 6, 4, scale=(0.4, 1, 1))
    for s in (-1, 1): box((0.03, 0.62, 0.06), (0.64, 0, 1.95), M('#f4f0e6'), rot=(s * 0.6, 0, 0))
    cyl(0.22, 0.2, (0.25, 0, 3.15), wd, verts=10); torus(0.22, 0.03, (0.25, 0, 3.25), wl, seg=10, rseg=4)
    poly([(0, 0), (0.45, 0.1), (0, 0.22)], 0.01, (0.25, 0, 3.45), blk, rot=(math.pi / 2, 0, 0))
    for y in (-0.9, 0.9): seg((0.25, y, 2.95), (1.7, y * 0.2, 1.2), 0.012, rope, verts=4); seg((0.25, y * 0.8, 1.65), (-1.4, y * 0.5, 1.25), 0.012, rope, verts=4)
    # kahur ninas
    cyl(0.12, 0.7, (1.25, 0, 1.18), iron, verts=12, rot=(0, math.pi / 2 - 0.1, 0)); cyl(0.15, 0.1, (1.58, 0, 1.22), iron, verts=12, rot=(0, math.pi / 2, 0))
    box((0.4, 0.34, 0.14), (1.15, 0, 1.06), wd)
    # rool ahtris
    seg((-1.25, 0, 1.0), (-1.25, 0, 1.55), 0.05, wd)
    # kirst tekil
    box((0.4, 0.3, 0.24), (-0.95, 0.35, 1.12), wd, bevel=0.02); box((0.42, 0.32, 0.03), (-0.95, 0.35, 1.2), gold)
    # telgede raam
    for x in (-1.0, 1.0): box((0.18, 1.6, 0.14), (x, 0, 0.52), wd)
    rig.group('body')
    torus(0.24, 0.03, (-1.25, 0, 1.6), wl, rot=(0, math.pi / 2, 0), seg=12, rseg=4)
    for k in range(8):
        a = k / 8 * math.pi * 2; seg((-1.25, math.cos(a) * 0.06, 1.6 + math.sin(a) * 0.06), (-1.25, math.cos(a) * 0.34, 1.6 + math.sin(a) * 0.34), 0.02, wd, verts=4)
    rig.group('helm', (-1.25, 0, 1.6))
    for (x, y) in [(1.0, 0.86), (1.0, -0.86), (-1.0, 0.86), (-1.0, -0.86)]:
        cyl(0.46, 0.12, (x, y, 0.46), wd, verts=16, rot=(math.pi / 2, 0, 0)); cyl(0.4, 0.14, (x, y, 0.46), wood, verts=16, rot=(math.pi / 2, 0, 0))
        torus(0.45, 0.025, (x, y + (0.07 if y > 0 else -0.07), 0.46), iron, rot=(math.pi / 2, 0, 0), seg=16, rseg=4)
        cyl(0.1, 0.2, (x, y, 0.46), iron, verts=8, rot=(math.pi / 2, 0, 0))
        for k in range(6):
            a = k / 6 * math.pi * 2; box((0.06, 0.08, 0.36), (x + math.cos(a) * 0.2, y + (0.02 if y > 0 else -0.02), 0.46 + math.sin(a) * 0.2), wl, rot=(0, -a + math.pi / 2, 0))
        rig.group('wheel_%s%s' % ('F' if x > 0 else 'R', 'L' if y > 0 else 'R'), (x, y, 0.46))
    rig.empty('seat', (-0.35, 0, 1.0))
    return export_rig('r_paat', rig)

# ------------------------------------------------------------------ VÕLUR: lendav pada
def r_pada():
    reset(); rig = Rig()
    iron = M('#2a2c33', rough=0.55, metallic=0.55); ir2 = M('#40434c', rough=0.5, metallic=0.6); gold = M('#e0b64a', rough=0.35, metallic=0.7); green = M('#5cff5a', emissive='#40ff40', strength=1.4); rune = M('#c070ff', emissive='#b050ff', strength=1.4); wood = M('#6a4424'); straw = M('#d8b860', rough=0.95)
    lathe([(0.3, 0.35), (0.75, 0.45), (1.0, 0.7), (1.08, 1.0), (1.02, 1.25), (0.95, 1.32), (1.05, 1.36), (1.06, 1.42), (0.92, 1.42)], 24, (0, 0, 0), iron, smooth=True)
    torus(1.0, 0.06, (0, 0, 1.4), ir2, seg=28, rseg=6)
    torus(1.075, 0.04, (0, 0, 1.0), gold, seg=28, rseg=5)
    for k in range(12):   # ruunid
        a = k / 12 * math.pi * 2
        box((0.04, 0.1, 0.14), (math.cos(a) * 1.08, math.sin(a) * 1.08, 0.86), rune, rot=(0, 0, a))
    for s in (-1, 1): torus(0.18, 0.04, (0, s * 1.08, 1.22), ir2, rot=(0, 0, 0), seg=10, rseg=4)
    cyl(0.93, 0.04, (0, 0, 1.3), green, verts=24)   # leem
    # nina: pealuu + latern
    sphere(0.2, (1.1, 0, 1.1), M('#efe6d0'), 10, 7, scale=(0.7, 1, 1)); box((0.1, 0.18, 0.1), (1.18, 0, 0.94), M('#efe6d0'))
    for y in (-0.07, 0.07): sphere(0.05, (1.24, y, 1.13), green, 6, 4)
    seg((0.9, 0.55, 1.4), (1.25, 0.7, 1.9), 0.03, iron); cyl(0.1, 0.22, (1.3, 0.72, 1.82), M('#ffd060', emissive='#ffb030', strength=1.5), verts=6)
    cone(0.12, 0.12, (1.3, 0.72, 1.98), iron, verts=6)
    # luud ristis taga (mootor)
    for s in (-1, 1):
        seg((-0.6, s * 0.75, 1.0), (-2.0, s * 0.55, 1.3), 0.04, wood, verts=6)
        cone(0.2, 0.55, (-2.2, s * 0.55, 1.34), straw, verts=10, rot=(0, -math.pi / 2 - 0.2, 0))
        torus(0.06, 0.02, (-1.95, s * 0.56, 1.29), M('#c03028'), rot=(0, math.pi / 2, 0), seg=8, rseg=4)
    rig.group('body')
    for k in range(6):
        a = k / 6 * math.pi * 2; sphere(0.09 + 0.04 * (k % 2), (math.cos(a) * 0.5, math.sin(a) * 0.5, 1.33), green, 8, 5)
    rig.group('bubbles', (0, 0, 1.3))
    for k in range(5):
        a = k / 5 * math.pi * 2; cone(0.22, 0.75, (math.cos(a) * 0.4, math.sin(a) * 0.4, 0.05), M('#d070ff', emissive='#b040ff', strength=2.0), verts=8, rot=(math.pi, 0, 0))
    cone(0.3, 1.0, (0, 0, -0.05), M('#ffffff', emissive='#f0c0ff', strength=2.2), verts=10, rot=(math.pi, 0, 0))
    rig.group('flame', (0, 0, 0.35))
    for s in (-1, 1):
        nm = 'wingL' if s > 0 else 'wingR'
        poly([(0, 0), (0.9, 0.35), (0.75, 0.05), (1.05, -0.05), (0.7, -0.25), (0.85, -0.45), (0.3, -0.25)], 0.03, (-0.1, s * 1.0, 1.2), M('#3a2050', rough=0.8), rot=(0, 0, s * math.pi / 2))
        seg((-0.1, s * 1.0, 1.2), (-0.1 + 0.0, s * 1.9, 1.55), 0.025, iron, verts=5)
        rig.group(nm, (-0.1, s * 1.0, 1.2))
    rig.empty('seat', (0, 0, 0.95))
    return export_rig('r_pada', rig)

# ------------------------------------------------------------------ KRÜPT: kirstukelk
def r_kelk():
    reset(); rig = Rig()
    wood = M('#4a2e1e', rough=0.8); wd = M('#2e1a10'); satin = M('#7a2a8a', rough=0.6, emissive='#3a0a4a', strength=0.3); iron = M('#3a3e48', rough=0.45, metallic=0.7); bone = M('#efe6d0'); grn = M('#70ff70', emissive='#40ff60', strength=1.8); brass = M('#b08a3a', rough=0.4, metallic=0.7)
    outline = [(1.6, 0), (1.1, 0.48), (-1.5, 0.36), (-1.5, -0.36), (1.1, -0.48)]
    poly(outline, 0.1, (0, 0, 0.7), wood, bevel=0.02)      # põhi
    for i in range(len(outline)):
        a, b = Vector((*outline[i], 0)), Vector((*outline[(i + 1) % len(outline)], 0)); c = (a + b) / 2; d = b - a; L = d.length
        box((L + 0.06, 0.1, 0.55), (c.x, c.y, 1.05), wood, rot=(0, 0, math.atan2(d.y, d.x)), bevel=0.02)
        box((L + 0.08, 0.12, 0.06), (c.x, c.y, 1.33), wd, rot=(0, 0, math.atan2(d.y, d.x)))
        box((L - 0.1, 0.02, 0.4), (c.x * 0.94, c.y * 0.9, 1.04), satin, rot=(0, 0, math.atan2(d.y, d.x)))
    for (x, y) in outline: cyl(0.06, 0.62, (x * 1.0, y * 1.0, 1.03), brass, verts=8)
    # poolik kaas tagaosas lahti (seljatugi) ristiga
    poly([(0.0, 0.36), (1.25, 0.4), (1.25, -0.4), (0.0, -0.36)], 0.09, (-1.5, 0, 1.36), wood, rot=(0, math.radians(-68), 0), bevel=0.02)
    cr = M('#c8b070', rough=0.4, metallic=0.6)
    box((0.03, 0.08, 0.8), (-1.36, 0, 1.96), cr, rot=(0, math.radians(22), 0)); box((0.03, 0.42, 0.08), (-1.31, 0, 2.08), cr, rot=(0, math.radians(22), 0))
    for y in (-0.3, 0.3): cyl(0.05, 0.12, (-1.5, y, 1.36), brass, verts=8, rot=(math.pi / 2, 0, 0))
    # jalased: kaarjas nina
    for y in (-0.42, 0.42):
        pts = [(-1.7, 0.12), (-0.8, 0.08), (0.4, 0.08), (1.4, 0.12), (1.9, 0.3), (2.15, 0.6), (2.1, 0.88), (1.9, 0.92)]
        for i in range(len(pts) - 1): seg((pts[i][0], y, pts[i][1]), (pts[i + 1][0], y, pts[i + 1][1]), 0.05, iron, verts=6)
        sphere(0.07, (1.9, y, 0.92), iron, 8, 5)
        for x in (-1.2, -0.2, 0.8): seg((x, y, 0.1), (x, y * 0.85, 0.7), 0.035, iron, verts=6)
        seg((-1.7, y, 0.12), (-1.85, y, 0.32), 0.04, iron, verts=6)
    for x in (-1.2, 0.8): seg((x, -0.42, 0.4), (x, 0.42, 0.4), 0.03, iron, verts=6)
    # pealuu ninal + ketid
    sphere(0.24, (1.75, 0, 1.1), bone, 12, 8, scale=(0.85, 1, 1)); box((0.14, 0.24, 0.12), (1.86, 0, 0.9), bone, bevel=0.02)
    for y in (-0.09, 0.09): sphere(0.065, (1.92, y, 1.12), grn, 8, 5)
    for k in range(4): box((0.02, 0.03, 0.06), (1.95, -0.06 + k * 0.04, 0.88), M('#3a3a30'))
    for y in (-1, 1):
        seg((1.75, y * 0.15, 0.95), (2.05, y * 0.42, 0.9), 0.025, bone, verts=5); seg((1.75, y * 0.15, 0.95), (2.05, -y * 0.42, 0.75), 0.025, bone, verts=5)
    for y in (-0.5, 0.5):
        for k in range(5): torus(0.04, 0.012, (1.55 + k * 0.08, y * (1 - k * 0.12), 1.3 - k * 0.07), iron, rot=(0, k % 2 * 1.57, 0), seg=6, rseg=3)
    # laternad
    for y in (-0.42, 0.42):
        seg((1.0, y, 1.3), (1.0, y, 2.0), 0.03, iron, verts=6); seg((1.0, y, 2.0), (1.2, y, 2.05), 0.025, iron, verts=5)
        box((0.16, 0.16, 0.22), (1.22, y, 1.88), M('#c8f0c0', emissive='#70ff70', strength=1.2)); box((0.2, 0.2, 0.04), (1.22, y, 2.0), iron); box((0.2, 0.2, 0.04), (1.22, y, 1.76), iron)
    rig.group('body')
    for y in (-0.42, 0.42): cone(0.06, 0.18, (1.22, y, 1.87), M('#ffffff', emissive='#90ff90', strength=2.5), verts=6)
    rig.group('glow', (1.22, 0, 1.88))
    rig.empty('seat', (-0.1, 0, 0.8))
    return export_rig('r_kelk', rig)

def build_soit():
    for f in (r_takso, r_traktor, r_kapsel, r_paat, r_pada, r_kelk): f()
