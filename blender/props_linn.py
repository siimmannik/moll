"""Linna esemed (c_*). python3 blender/props.py linn"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from props import *

CONC = '#8a8c90'; CONC_D = '#5a5c62'; BRICK = '#8a5a4a'; BRICK_D = '#6a4238'; GLASS = '#1a1d26'; LIT = '#ffe3a0'; STEEL = '#50555e'; ASPH = '#2c2e34'
def win(x, z, lit, w=1.0, h=1.0, y=-0.27):
    box((w, 0.06, h), (x, y, z), M(LIT, rough=0.4, emissive='#ffd070', strength=0.9) if lit else M(GLASS, rough=0.2, metallic=0.3))
    box((w + 0.16, 0.12, 0.08), (x, y - 0.03, z - h / 2 - 0.04), M(CONC_D)); box((0.06, 0.1, h), (x, y - 0.02, z), M(CONC_D))
    if lit and random.random() < 0.4: box((w * 0.8, 0.02, h * 0.35), (x, y + 0.02, z + h * 0.2), M('#2a2d34'))

def c_facade():
    """Majafassaad 4 lai × 6 kõrge × 0.5 sügav: tellis, aknad, karniisid, tuletõrjeredel, konditsioneer."""
    reset(); random.seed(3)
    brick = M(BRICK); bd = M(BRICK_D); st = M(STEEL, rough=0.5, metallic=0.4)
    box((4.0, 0.5, 6.0), (0, 0, 3.0), brick)
    # tellisemuster: horisontaalsed vaod
    for z in [0.6 + k * 0.55 for k in range(10)]: box((4.02, 0.52, 0.04), (0, 0, z), bd)
    box((4.2, 0.6, 0.18), (0, 0, 0.09), M(CONC_D)); box((4.3, 0.7, 0.25), (0, 0, 6.05), M(CONC))
    for k in range(6): box((0.5, 0.2, 0.3), (-1.75 + k * 0.7, -0.35, 5.95), M(CONC_D))
    for r in range(3):
        for c in range(2):
            win(-0.9 + c * 1.8, 1.2 + r * 1.7, random.random() < 0.5)
    # tuletõrjeredel paremal
    for r in range(2):
        z = 2.2 + r * 1.7; box((1.2, 0.8, 0.05), (1.3, -0.65, z), st); box((1.2, 0.05, 0.8), (1.3, -1.02, z + 0.4), st)
        for k in range(5): box((0.04, 0.04, 0.8), (0.8 + k * 0.25, -1.02, z + 0.4), st)
        seg((1.8, -0.7, z), (0.9, -0.7, z + 1.7), 0.04, st, verts=5)
    box((0.9, 0.5, 0.5), (-1.3, -0.5, 5.0), st); cyl(0.18, 0.05, (-1.3, -0.77, 5.0), M('#2a2a2a'), verts=10, rot=(math.pi / 2, 0, 0))
    seg((1.9, -0.32, 0.2), (1.9, -0.32, 5.9), 0.06, M('#3a3f48'), verts=6)
    return export('c_facade')

def c_facade2():
    """Betoonfassaad varikatuse ja poeaknaga."""
    reset(); random.seed(5)
    conc = M('#b8b0a0'); cd = M('#8a8478'); st = M(STEEL, rough=0.5, metallic=0.4); awn = M('#d82a2a')
    box((4.0, 0.5, 6.0), (0, 0, 3.0), conc)
    for z in (2.9, 4.6): box((4.05, 0.55, 0.12), (0, 0, z), cd)
    box((4.3, 0.7, 0.25), (0, 0, 6.05), cd); box((4.2, 0.6, 0.18), (0, 0, 0.09), cd)
    # poeaken + uks
    box((1.6, 0.06, 1.4), (-0.9, -0.27, 1.2), M(LIT, rough=0.3, emissive='#ffe0a0', strength=0.7)); box((1.75, 0.1, 0.1), (-0.9, -0.29, 0.45), st); box((1.75, 0.1, 0.1), (-0.9, -0.29, 1.95), st)
    box((0.9, 0.08, 2.0), (1.0, -0.27, 1.0), M('#2a3a5a')); box((0.3, 0.03, 0.6), (1.0, -0.32, 1.2), M(LIT, emissive='#ffe0a0', strength=0.5)); sphere(0.05, (1.35, -0.33, 1.0), st, 6, 4)
    # varikatus
    for k in range(6): box((0.6, 1.0, 0.04), (-1.5 + k * 0.6, -0.75, 2.3), awn if k % 2 else M('#f0e6c0'), rot=(0.35, 0, 0))
    box((3.7, 0.06, 0.25), (0, -1.2, 2.12), awn)
    for r in range(2):
        for c in range(3): win(-1.3 + c * 1.3, 3.7 + r * 1.6, random.random() < 0.5, 0.9, 1.0)
    box((1.6, 0.3, 0.5), (0, -0.4, 5.3), M('#ff4fa3', emissive='#ff4fa3', strength=0.9)); box((1.7, 0.1, 0.6), (0, -0.28, 5.3), M('#1a1a22'))
    return export('c_facade2')

def c_lamp():
    reset(); st = M(STEEL, rough=0.5, metallic=0.4)
    cyl(0.3, 0.12, (0, 0, 0.06), M('#2b2f36'), verts=8); lathe([(0.16, 0.1), (0.12, 0.6), (0.1, 4.6), (0.14, 4.8)], 8, (0, 0, 0), st)
    seg((0, 0, 4.7), (0.9, 0, 5.0), 0.06, st, verts=6); box((0.8, 0.4, 0.18), (1.2, 0, 5.0), M('#3a3f48')); box((0.7, 0.32, 0.06), (1.2, 0, 4.9), M('#fff2c0', emissive='#fff2c0', strength=1.2))
    box((0.5, 0.05, 0.36), (0, -0.14, 3.0), M('#2a6ad8', emissive='#2a6ad8', strength=0.3)); box((0.5, 0.05, 0.1), (0, -0.14, 3.25), M('#f0f0f0'))
    torus(0.14, 0.03, (0, 0, 1.2), M('#2b2f36'), seg=8, rseg=4)
    return export('c_lamp')

def _prof(points, width, y0, mat, bevel=0.0, name='prof'):
    """Külgprofiil X(pikkus)-Z(kõrgus) tasandil, ekstrudeeritud Y suunas laiusega width (algus y0)."""
    return poly(points, width, (0, y0 + width, 0), mat, rot=(math.pi / 2, 0, 0), name=name, bevel=bevel)

def GLASS():
    """Poolläbipaistev tume klaas (glTF alphaMode BLEND)."""
    k = ('glass', 0, 0, None, 0)
    if k in MATS: return MATS[k]
    m = C.material('glass', C.rgb('#8fb8d8'), rough=0.05, metallic=0.2)
    bsdf = m.node_tree.nodes['Principled BSDF']; bsdf.inputs['Alpha'].default_value = 0.42
    try: m.surface_render_method = 'BLENDED'
    except Exception: m.blend_method = 'BLEND'
    MATS[k] = m; return m

def _wheels(pts, r=0.36, w=0.3, rim_r=0.2, caliper='#d82020'):
    tire = M('#1a1a1a', rough=0.9); tread = M('#111111', rough=0.95); rim = M('#c8ccd4', rough=0.35, metallic=0.7); hub = M('#3a3f48'); disc = M('#8a8f9c', rough=0.4, metallic=0.6); cal = M(caliper, rough=0.5)
    for (x, y) in pts:
        sy = 1 if y > 0 else -1
        cyl(r, w, (x, y, r), tire, verts=16, rot=(math.pi / 2, 0, 0), bevel=0.05)
        for k in range(12):   # turvis
            a = k / 12 * math.pi * 2
            box((0.07, w + 0.01, 0.03), (x + math.cos(a) * r, y, r + math.sin(a) * r), tread, rot=(0, -a, 0))
        cyl(rim_r, w + 0.04, (x, y, r), rim, verts=10, rot=(math.pi / 2, 0, 0))
        cyl(rim_r * 0.92, w + 0.06, (x, y, r), disc, verts=10, rot=(math.pi / 2, 0, 0))
        cyl(rim_r * 0.35, w + 0.1, (x, y, r), hub, verts=8, rot=(math.pi / 2, 0, 0))
        for k in range(5):   # kodarad + mutrid
            a = k / 5 * math.pi * 2
            box((0.06, w + 0.08, rim_r * 0.9), (x + math.cos(a) * rim_r * 0.5, y, r + math.sin(a) * rim_r * 0.5), rim, rot=(0, -a, 0))
            sphere(0.018, (x + math.cos(a + 0.6) * rim_r * 0.22, y + sy * (w / 2 + 0.05), r + math.sin(a + 0.6) * rim_r * 0.22), hub, 6, 4)
        box((0.16, 0.05, 0.22), (x, y - sy * 0.02, r + 0.1), cal)   # pidurisadul

def _lights(xf, xb, z, ys=(-0.62, 0.62), w=0.34):
    hl = M('#fff4c0', emissive='#fff0a0', strength=1.0); tl = M('#ff3030', emissive='#ff2020', strength=1.0); amber = M('#ffa020', emissive='#ff9010', strength=0.8); rimm = M('#15171c'); fog = M('#e8f0ff', emissive='#dfe8ff', strength=0.5)
    for y in ys:
        sy = 1 if y > 0 else -1
        box((0.1, w + 0.06, 0.26), (xf - 0.02, y, z), rimm, bevel=0.02); box((0.08, w, 0.2), (xf, y, z), hl, bevel=0.02)
        box((0.1, w + 0.06, 0.22), (xb + 0.02, y, z), rimm, bevel=0.02); box((0.08, w, 0.16), (xb, y, z), tl, bevel=0.02)
        box((0.06, 0.12, 0.1), (xf - 0.01, y + sy * 0.25, z - 0.02), amber)
        box((0.06, 0.12, 0.08), (xb + 0.01, y - sy * 0.22, z + 0.02), M('#f4f4f0'))   # tagurdustuli
        cyl(0.06, 0.04, (xf, y * 0.85, z - 0.28), fog, verts=8, rot=(0, math.pi / 2, 0))   # udutuli

def _trim(x1, x2, y, z, mat):
    box((abs(x2 - x1), 0.05, 0.08), ((x1 + x2) / 2, y, z), mat)

def _bumper(x, width, z=0.5, h=0.16, mat=None):
    blk = mat or M('#15171c')
    box((0.16, width, h), (x, 0, z), blk, bevel=0.03)
    s = 1 if x > 0 else -1
    for k in range(3): box((0.03, width * 0.5, 0.025), (x + s * 0.08, 0, z - 0.03 + k * 0.035), M('#2a2d34'))   # alumine võre
    box((0.04, 0.5, 0.14), (x + s * 0.09, 0, z + 0.02), M('#e8e8e0'))   # numbrimärk
    for k in range(3): box((0.012, 0.1, 0.06), (x + s * 0.12, -0.15 + k * 0.15, z + 0.02), M('#1a1d26'))   # "tekst"

def _interior(x0, x1, y_half, floor_z, seat_z, glass_top, dark, seatmat):
    """Istmed, rool, armatuur – paistavad läbi klaasi (seat_z = salongi põranda kõrgus)."""
    for (x, y) in [(x0, -0.4), (x0, 0.4)]:
        box((0.44, 0.44, 0.1), (x, y, seat_z + 0.06), seatmat, bevel=0.02); box((0.1, 0.42, 0.3), (x - 0.2, y, seat_z + 0.24), seatmat, bevel=0.02)
    box((0.44, y_half * 1.5, 0.1), (x1, 0, seat_z + 0.06), seatmat, bevel=0.02); box((0.1, y_half * 1.5, 0.3), (x1 - 0.2, 0, seat_z + 0.24), seatmat, bevel=0.02)
    box((0.28, y_half * 1.7, 0.12), (x0 + 0.62, 0, seat_z + 0.13), dark, bevel=0.02)   # armatuur
    torus(0.11, 0.02, (x0 + 0.42, 0.4, seat_z + 0.26), dark, seg=12, rseg=5, rot=(0, math.radians(65), 0))   # rool
    box((0.2, 0.03, 0.03), (x0 + 0.52, 0.4, seat_z + 0.2), dark, rot=(0, 0.5, 0))

def _pillars(pts_glass, y_half, body, thick=0.05):
    """A/B/C piilarid + aknaraam klaasi servade järgi (pts_glass: profiilipunktid, tagant ette)."""
    for y in (-y_half, y_half):
        for k in range(len(pts_glass) - 1):
            (xa, za), (xb, zb) = pts_glass[k], pts_glass[k + 1]
            L = math.hypot(xb - xa, zb - za); ang = math.atan2(zb - za, xb - xa)
            box((L + 0.02, thick, 0.05), ((xa + xb) / 2, y, (za + zb) / 2), body, rot=(0, -ang, 0))   # raam piki klaasi serva
        (x0, z0) = pts_glass[0]; (x1, z1) = pts_glass[-1]
        box((0.06, thick, z0 - 0.3), (x0, y, z0 - (z0 - 0.3) / 2 + 0.02), body); box((0.06, thick, z1 - 0.3), (x1, y, z1 - (z1 - 0.3) / 2 + 0.02), body)

def _seams(xs, y_half, z0, z1, mat):
    for y in (-y_half, y_half):
        for x in xs: box((0.02, 0.03, z1 - z0), (x, y, (z0 + z1) / 2), mat)
        box((xs[-1] - xs[0], 0.03, 0.02), ((xs[0] + xs[-1]) / 2, y, z0), mat)

def _mirrors(x, y_half, z, body):
    gl = M('#c8d8e8', rough=0.1, metallic=0.6)
    for y in (-y_half, y_half):
        sy = 1 if y > 0 else -1
        box((0.16, 0.22, 0.12), (x, y + sy * 0.08, z), body, bevel=0.02); box((0.02, 0.18, 0.1), (x - 0.08, y + sy * 0.08, z), gl); box((0.06, 0.1, 0.04), (x, y, z - 0.02), body)

def _wipers(x, z, ang):
    d = M('#15171c')
    for y in (-0.35, 0.25): box((0.5, 0.025, 0.02), (x, y, z), d, rot=(0, ang, 0.35))

def _common_car(prof, gl, width, body, body_d, wheel_pts, seat_c, wheel_r=0.36, cabin=True):
    glass = GLASS(); blk = M('#15171c'); chrome = M('#c8ccd4', rough=0.3, metallic=0.8); dark = M('#1c1f26'); seat = M(seat_c, rough=0.9)
    yh = width / 2
    _prof(prof, width, -yh, body, bevel=0.05, name='body')
    if cabin:
        _prof(gl, width - 0.06, -yh + 0.03, glass, name='glass')
        _pillars(gl, yh - 0.01, body)
        flat = [pt for pt in gl if abs(pt[1] - max(z for _, z in gl)) < 0.02]   # katuse lame osa
        if len(flat) >= 2: box((flat[-1][0] - flat[0][0] + 0.1, width, 0.07), ((flat[0][0] + flat[-1][0]) / 2, 0, flat[0][1] + 0.02), body, bevel=0.02)
        box((gl[-1][0] - gl[0][0] - 0.1, width - 0.2, 0.06), ((gl[0][0] + gl[-1][0]) / 2, 0, gl[0][1] - 0.02), dark)   # salongi põrand
    else:
        _prof(gl, width + 0.04, -yh - 0.02, glass, name='glass')
    box((3.7, width - 0.2, 0.22), (0, 0, 0.36), blk)   # põhi
    for (x, y) in wheel_pts: cyl(wheel_r + 0.09, 0.16, (x, y * 1.075, wheel_r + 0.06), body_d, verts=16, rot=(math.pi / 2, 0, 0))   # rattakoopad
    _wheels(wheel_pts, r=wheel_r)
    for y in (-yh, yh): _trim(wheel_pts[0][0] + 0.5, wheel_pts[1][0] - 0.5, y, 0.5, blk)   # külgkarp
    for y in (-yh - 0.01, yh + 0.01): _trim(-1.6, 1.6, y, 0.64, chrome)
    cyl(0.03, 0.14, (-1.6, 0, 0.48), blk, verts=6, rot=(0, math.pi / 2, 0)); cyl(0.045, 0.1, (-1.98, -0.55, 0.45), chrome, verts=8, rot=(0, math.pi / 2, 0))   # väljalaske toru
    return glass, blk, chrome, dark, seat

def c_car():
    """Sedaan: kumer kere, läbipaistev klaas + salong, piilarid, ukseliinid, detailsed rattad."""
    reset()
    body = M('#d8402e', rough=0.3, metallic=0.25); body_d = M('#8a261c', rough=0.4)
    prof = [(-1.98, 0.42), (-1.98, 0.82), (-1.75, 0.9), (-1.1, 0.96), (1.1, 0.96), (1.25, 0.92), (1.85, 0.86), (1.98, 0.7), (1.98, 0.42)]
    gl = [(-1.1, 0.94), (-0.76, 1.3), (-0.2, 1.4), (0.5, 1.4), (0.84, 1.26), (1.1, 0.94)]
    wp = [(-1.2, 0.8), (1.2, 0.8), (-1.2, -0.8), (1.2, -0.8)]
    glass, blk, chrome, dark, seat = _common_car(prof, gl, 1.72, body, body_d, wp, '#3a2a22')
    _interior(0.15, -0.7, 0.86, 0.5, 0.97, 1.3, dark, seat)
    _seams([-1.05, 0.06, 1.12], 0.87, 0.5, 0.95, body_d)
    for y in (-0.88, 0.88): box((0.24, 0.05, 0.05), (-0.45, y, 0.88), chrome); box((0.24, 0.05, 0.05), (0.55, y, 0.88), chrome)
    cyl(0.07, 0.02, (-1.5, -0.87, 0.85), body_d, verts=8, rot=(math.pi / 2, 0, 0))   # kütusekork
    _bumper(1.98, 1.76); _bumper(-1.98, 1.76)
    _lights(2.0, -2.0, 0.72)
    for k in range(4): box((0.03, 1.0, 0.025), (2.0, 0, 0.55 + k * 0.06), chrome)   # iluvõre ribid
    sphere(0.05, (2.02, 0, 0.66), chrome, 8, 5)   # embleem
    _mirrors(0.95, 0.86, 1.02, body); _wipers(1.0, 1.05, -0.6)
    box((0.6, 0.8, 0.02), (0.1, 0, 1.46), dark)   # katuseluuk
    box((0.3, 1.2, 0.05), (-1.85, 0, 0.94), body, bevel=0.01)   # tagatiib
    cyl(0.02, 0.4, (-0.9, 0.55, 1.6), blk, verts=4)   # antenn
    return export('c_car')

def c_taxi():
    """Kollane takso: ruuduline riba mõlemal küljel, valgustatud katusesilt, salong."""
    reset()
    body = M('#f2c11a', rough=0.35, metallic=0.15); body_d = M('#9a7808', rough=0.4); wht = M('#f4f4f0'); blk = M('#15171c')
    prof = [(-1.98, 0.42), (-1.98, 0.86), (-1.6, 0.94), (-1.06, 1.0), (1.14, 1.0), (1.3, 0.95), (1.85, 0.88), (1.98, 0.7), (1.98, 0.42)]
    gl = [(-1.06, 0.98), (-0.74, 1.34), (-0.2, 1.44), (0.55, 1.44), (0.88, 1.29), (1.14, 0.98)]
    wp = [(-1.2, 0.8), (1.2, 0.8), (-1.2, -0.8), (1.2, -0.8)]
    glass, blk, chrome, dark, seat = _common_car(prof, gl, 1.72, body, body_d, wp, '#2a2a30')
    _interior(0.2, -0.65, 0.86, 0.5, 1.0, 1.34, dark, seat)
    _seams([-1.0, 0.1, 1.16], 0.87, 0.5, 0.98, body_d)
    for y in (-0.885, 0.885):
        for k in range(12): box((0.28, 0.03, 0.1), (-1.7 + k * 0.3, y, 0.8 + (0.1 if k % 2 else 0)), blk if k % 2 else wht)
    for y in (-0.88, 0.88): box((0.24, 0.05, 0.05), (-0.4, y, 0.9), chrome); box((0.24, 0.05, 0.05), (0.6, y, 0.9), chrome)
    _bumper(1.98, 1.76); _bumper(-1.98, 1.76)
    _lights(2.0, -2.0, 0.74)
    for k in range(4): box((0.03, 1.0, 0.025), (2.0, 0, 0.56 + k * 0.06), chrome)
    _mirrors(0.98, 0.86, 1.06, body); _wipers(1.04, 1.08, -0.6)
    box((0.8, 0.28, 0.24), (0.15, 0, 1.62), M('#fff6c0', emissive='#ffe070', strength=0.9), bevel=0.03)
    for k in range(4): box((0.12, 0.3, 0.1), (-0.12 + k * 0.18, 0, 1.62), blk)   # "TAXI"
    box((0.1, 0.5, 0.06), (0.15, 0, 1.49), blk)
    cyl(0.02, 0.4, (-0.9, 0.55, 1.62), blk, verts=4)
    return export('c_taxi')

def c_van():
    """Kaubik: kõrge kere, ümar esiosa, liuguks, tagaredel, katuseraam ja -ventilaator, salong."""
    reset()
    body = M('#2f6fd0', rough=0.35, metallic=0.2); body_d = M('#1a3f80', rough=0.4); st = M('#8a8f9c', rough=0.5, metallic=0.5); wht = M('#f4f4f0')
    prof = [(-2.1, 0.42), (-2.1, 1.85), (-1.9, 1.98), (0.3, 1.98), (0.75, 1.9), (1.2, 1.45), (1.6, 1.05), (2.05, 0.98), (2.1, 0.7), (2.1, 0.42)]
    gl = [(0.72, 1.25), (0.78, 1.82), (1.15, 1.45), (1.5, 1.1)]
    wp = [(-1.3, 0.85), (1.25, 0.85), (-1.3, -0.85), (1.25, -0.85)]
    glass, blk, chrome, dark, seat = _common_car(prof, gl, 1.8, body, body_d, wp, '#2a2a30', wheel_r=0.38, cabin=False)
    glass = M('#1a2a3a', rough=0.15, metallic=0.5)
    for y in (-0.91, 0.91): box((0.7, 0.04, 0.5), (0.35, y, 1.55), glass); box((0.74, 0.05, 0.04), (0.35, y, 1.8), body_d); box((0.74, 0.05, 0.04), (0.35, y, 1.3), body_d); box((0.04, 0.05, 0.54), (0.72, y, 1.55), body_d); box((0.04, 0.05, 0.54), (-0.02, y, 1.55), body_d)   # esiuste aknad raamiga
    for y in (-0.905, 0.905):
        box((0.02, 0.03, 1.4), (-0.05, y, 1.15), body_d); box((0.02, 0.03, 1.4), (-1.3, y, 1.15), body_d); box((1.25, 0.03, 0.02), (-0.68, y, 0.5), body_d)   # liugukse jooned
        box((0.3, 0.05, 0.05), (-0.25, y, 1.1), chrome); box((3.6, 0.04, 0.18), (-0.1, y, 1.0), wht)   # käepide + külgtriip
        box((0.03, 0.03, 0.9), (-2.11, y * 0.02, 1.2), blk)
    box((0.05, 1.5, 1.0), (-2.11, 0, 1.25), body_d); box((0.05, 1.2, 0.35), (-2.13, 0, 1.6), glass)   # tagauksed + aknad
    box((0.03, 0.03, 0.9), (-2.14, 0, 1.25), blk)
    for y in (-0.3, 0.3): box((0.05, 0.05, 0.9), (-2.16, y, 1.15), body_d)   # tagauste liigendjooned
    for z in (0.7, 1.0, 1.3, 1.6): box((0.06, 0.4, 0.04), (-2.18, 0.65, z), st)   # tagaredel
    box((0.06, 0.04, 1.1), (-2.18, 0.47, 1.15), st); box((0.06, 0.04, 1.1), (-2.18, 0.83, 1.15), st)
    _bumper(2.1, 1.84, h=0.18); _bumper(-2.1, 1.84, h=0.18)
    _lights(2.12, -2.12, 0.76, ys=(-0.66, 0.66))
    for k in range(3): box((0.03, 1.1, 0.03), (2.1, 0, 0.6 + k * 0.08), chrome)
    _mirrors(1.1, 0.9, 1.4, body); _wipers(1.3, 1.5, -0.9)
    for y in (-0.7, 0.7): box((1.9, 0.06, 0.06), (-0.7, y, 2.04), st)
    for x in (-1.5, -0.7, 0.1): box((0.06, 1.46, 0.06), (x, 0, 2.04), st)
    box((0.5, 0.5, 0.12), (-1.6, 0, 2.06), blk, bevel=0.02)   # katuseventilaator
    box((1.0, 0.7, 0.35), (-0.4, 0, 2.2), M('#6a4a2a'), bevel=0.03)   # kast raamil
    return export('c_van')

def c_police():
    """Politseiauto: valge/sinine, vilkur, rammpuhver, prožektor, antenn."""
    reset()
    body = M('#f0f2f4', rough=0.3, metallic=0.2); body_d = M('#1a3f80', rough=0.4); blue = M('#1f4fc0', rough=0.35); blk = M('#15171c')
    prof = [(-1.98, 0.42), (-1.98, 0.84), (-1.72, 0.92), (-1.1, 0.96), (1.1, 0.96), (1.25, 0.92), (1.85, 0.86), (1.98, 0.7), (1.98, 0.42)]
    gl = [(-1.1, 0.94), (-0.76, 1.3), (-0.2, 1.4), (0.5, 1.4), (0.84, 1.26), (1.1, 0.94)]
    wp = [(-1.2, 0.8), (1.2, 0.8), (-1.2, -0.8), (1.2, -0.8)]
    glass, blk, chrome, dark, seat = _common_car(prof, gl, 1.72, body, body_d, wp, '#2a2a30')
    _interior(0.15, -0.7, 0.86, 0.5, 0.97, 1.3, dark, seat)
    _seams([-1.05, 0.06, 1.12], 0.87, 0.5, 0.95, M('#9aa0aa'))
    for y in (-0.885, 0.885): box((2.3, 0.03, 0.24), (0.05, y, 0.72), blue); box((0.06, 0.03, 0.34), (-1.05, y, 0.7), body)   # sinine külgriba
    box((1.0, 1.0, 0.02), (1.5, 0, 0.9), blue); box((1.2, 1.2, 0.02), (-1.45, 0, 0.97), blue)   # kapott + pagasiluuk
    box((1.2, 0.5, 0.12), (0.15, 0, 1.49), blk, bevel=0.02)   # vilkuri alus
    box((0.5, 0.42, 0.14), (-0.13, 0, 1.59), M('#ff3030', emissive='#ff2020', strength=1.6), bevel=0.02); box((0.5, 0.42, 0.14), (0.43, 0, 1.59), M('#3060ff', emissive='#2050ff', strength=1.6), bevel=0.02)
    box((0.12, 0.5, 0.16), (0.15, 0, 1.59), blk)
    for k in range(4): box((0.03, 1.0, 0.025), (2.0, 0, 0.55 + k * 0.06), chrome)
    _bumper(1.98, 1.76); _bumper(-1.98, 1.76)
    box((0.14, 1.2, 0.5), (2.12, 0, 0.6), blk); box((0.06, 1.3, 0.06), (2.16, 0, 0.82), blk); box((0.06, 1.3, 0.06), (2.16, 0, 0.42), blk)   # rammpuhver
    _lights(2.0, -2.0, 0.72)
    _mirrors(0.95, 0.86, 1.02, body); _wipers(1.0, 1.05, -0.6)
    cyl(0.07, 0.12, (0.95, 0.8, 1.12), blk, verts=8, rot=(0, math.pi / 2, 0)); cyl(0.06, 0.02, (0.97, 0.78, 1.16), M('#fff4c0', emissive='#fff0a0', strength=0.8), verts=8, rot=(0, math.pi / 2, 0))   # prožektor
    cyl(0.02, 0.6, (-1.2, -0.5, 1.5), blk, verts=4); cyl(0.02, 0.4, (-0.9, 0.55, 1.6), blk, verts=4)
    return export('c_police')

def c_dumpster():
    reset(); g = M('#3f8f4f'); gd = M('#2f6f3c'); st = M('#2b2f36')
    box((2.0, 1.2, 1.3), (0, 0, 0.75), g, bevel=0.03); box((2.06, 1.26, 0.16), (0, 0, 1.45), gd)
    box((2.06, 0.6, 0.14), (0, -0.33, 1.5), gd, rot=(0.25, 0, 0)); box((1.6, 0.06, 0.08), (0, -0.62, 1.05), gd)
    for x in (-0.8, 0.8):
        for y in (-0.45, 0.45): cyl(0.1, 0.16, (x, y, 0.08), st, verts=8)
    box((0.9, 0.04, 0.45), (-0.3, -0.63, 0.75), M('#d8d8d0')); box((0.6, 0.3, 0.5), (0.5, 0, 1.75), M('#1a1a1a')); box((0.4, 0.25, 0.4), (-0.5, 0.1, 1.72), M('#d8d0c0'))
    for x in (-0.6, 0.6): box((0.08, 1.22, 1.2), (x, 0, 0.75), gd)
    return export('c_dumpster')

def c_gascan():
    reset(); red = M('#d82a2a', rough=0.5); dark = M('#8a1a1a'); st = M(STEEL, rough=0.5, metallic=0.5)
    lathe([(0.42, 0), (0.5, 0.15), (0.5, 1.3), (0.42, 1.5), (0.2, 1.62)], 12, (0, 0, 0), red)
    for z in (0.35, 1.15): torus(0.51, 0.03, (0, 0, z), dark, seg=12, rseg=4)
    cyl(0.2, 0.3, (0, 0, 1.75), st, verts=8); box((0.3, 0.08, 0.08), (0.2, 0, 1.9), st); cyl(0.08, 0.3, (0.25, 0, 1.7), st, verts=6, rot=(0, math.pi / 2, 0))
    box((0.7, 0.05, 0.3), (0, -0.5, 0.85), M('#fff0a0', emissive='#fff0a0', strength=0.3)); box((0.45, 0.06, 0.1), (0, -0.52, 0.85), M('#1a1a1a'))
    return export('c_gascan')

def c_hydrant():
    reset(); red = M('#d82a2a'); st = M('#8a8f9c', rough=0.4, metallic=0.5)
    lathe([(0.22, 0), (0.26, 0.15), (0.2, 0.3), (0.2, 0.9), (0.26, 1.0), (0.22, 1.25), (0.08, 1.35)], 10, (0, 0, 0), red)
    for x in (-0.3, 0.3): cyl(0.1, 0.2, (x, 0, 0.7), red, verts=8, rot=(0, math.pi / 2, 0)); cyl(0.07, 0.06, (x * 1.35, 0, 0.7), st, verts=6, rot=(0, math.pi / 2, 0))
    cyl(0.1, 0.2, (0, -0.28, 0.7), red, verts=8, rot=(math.pi / 2, 0, 0)); cyl(0.05, 0.14, (0, 0, 1.4), st, verts=5)
    return export('c_hydrant')

def c_bench():
    reset(); wood = M('#8a5a2b'); st = M('#2b2f36')
    for k in range(3): box((2.2, 0.14, 0.05), (0, -0.2 + k * 0.2, 0.55), wood)
    for k in range(3): box((2.2, 0.05, 0.14), (0, 0.32, 0.75 + k * 0.2), wood)
    for x in (-1.0, 1.0):
        box((0.1, 0.55, 0.55), (x, -0.05, 0.28), st); box((0.1, 0.1, 0.7), (x, 0.32, 0.9), st); box((0.1, 0.3, 0.08), (x, 0.2, 0.6), st)
    return export('c_bench')

def c_tree():
    reset(); random.seed(4)
    conc = M(CONC); dirt = M('#5a4a3a'); bark = M('#5a4030'); leaf = M('#3f8a3a'); leaf2 = M('#4a9a44')
    box((1.7, 1.7, 0.6), (0, 0, 0.3), conc, bevel=0.04); box((1.5, 1.5, 0.1), (0, 0, 0.62), dirt)
    lathe([(0.2, 0.6), (0.14, 2.2), (0.1, 3.2)], 7, (0, 0, 0), bark)
    for i in range(5):
        a = i / 5 * math.pi * 2; seg((0, 0, 2.6), (math.cos(a) * 0.7, math.sin(a) * 0.7, 3.4), 0.05, bark, verts=5)
    ico(1.1, (0, 0, 3.4), leaf, sub=2, amp=0.2, freq=2, seed=1); ico(0.75, (0.5, 0.3, 3.9), leaf2, sub=1, amp=0.15, freq=2, seed=2); ico(0.7, (-0.6, -0.3, 3.0), leaf2, sub=1, amp=0.15, freq=2, seed=3)
    return export('c_tree')

def c_neon():
    reset(); st = M(STEEL, rough=0.5, metallic=0.4); blk = M('#1a1a22')
    lathe([(0.14, 0), (0.1, 0.2), (0.09, 3.0)], 7, (0, 0, 0), st)
    box((1.4, 0.16, 0.9), (0, 0, 3.1), blk); box((1.2, 0.04, 0.12), (0, -0.1, 3.3), M('#ff4fa3', emissive='#ff4fa3', strength=1.3)); box((0.7, 0.04, 0.12), (0.1, -0.1, 2.95), M('#40e0ff', emissive='#40e0ff', strength=1.3))
    box((0.1, 0.04, 0.9), (-0.55, -0.1, 3.1), M('#ff4fa3', emissive='#ff4fa3', strength=1.3)); torus(0.14, 0.03, (0.45, -0.1, 2.95), M('#40e0ff', emissive='#40e0ff', strength=1.3), rot=(math.pi / 2, 0, 0), seg=10, rseg=4)
    box((0.06, 0.06, 0.4), (0, 0.08, 3.8), st); box((0.5, 0.06, 0.06), (0, 0.08, 4.0), st)
    return export('c_neon')

def c_subway():
    reset(); conc = M(CONC); cd = M(CONC_D); st = M(STEEL, rough=0.5, metallic=0.4); blk = M('#0a0c12')
    box((2.4, 0.4, 0.5), (0, -1.2, 0.25), conc); box((2.4, 0.4, 0.5), (0, 1.2, 0.25), conc)
    for k in range(5): box((1.6, 0.34, 0.06), (0, -0.8 + k * 0.4, -0.03 - k * 0.07), blk if k else cd)
    for x in (-1.05, 1.05): cyl(0.07, 2.3, (x, 0, 1.15), st, verts=6)
    box((2.3, 0.6, 0.14), (0, 0, 2.3), st); box((2.0, 0.08, 0.36), (0, 0, 2.05), M(LIT, emissive='#ffd070', strength=1.0)); box((1.2, 0.02, 0.2), (0, -0.06, 2.05), M('#1a1d24'))
    for y in (-1.2, 1.2): box((2.0, 0.06, 0.06), (0, y, 0.8), st); box((0.06, 0.06, 0.6), (-1.0, y, 0.5), st); box((0.06, 0.06, 0.6), (1.0, y, 0.5), st)
    return export('c_subway')

def c_cone():
    reset(); o = M('#ff7020'); w = M('#f0f0f0')
    box((0.5, 0.5, 0.05), (0, 0, 0.025), o); cone(0.2, 0.6, (0, 0, 0.35), o, verts=8); cyl(0.13, 0.08, (0, 0, 0.35), w, verts=8, r2=0.1)
    return export('c_cone')

def c_kiosk():
    reset(); g = M('#2a6a4a'); gd = M('#1a4a34'); st = M(STEEL, rough=0.5, metallic=0.4)
    box((1.8, 1.4, 2.2), (0, 0, 1.1), g, bevel=0.03); box((1.9, 1.5, 0.2), (0, 0, 2.3), gd); box((1.6, 0.06, 1.0), (0, -0.72, 1.4), M(LIT, rough=0.3, emissive='#ffe0a0', strength=0.7))
    box((1.7, 0.06, 0.4), (0, -0.73, 0.5), M('#d8d8d0')); box((0.9, 0.04, 0.2), (0, -0.75, 1.95), M('#ff4fa3', emissive='#ff4fa3', strength=0.8))
    for k in range(3): box((0.25, 0.02, 0.36), (-0.55 + k * 0.5, -0.76, 0.5), M(['#d82a2a', '#2a6ad8', '#f0c020'][k]))
    return export('c_kiosk')

def c_skyscraper():
    """Astmeline pilvelõhkuja: kolm järjest kitsamat plokki, karniisid, tipp ja antenn."""
    reset(); random.seed(8)
    conc = M('#262b3a'); conc2 = M('#30364a'); lit = M(LIT, emissive='#ffd070', strength=0.8); dark = M('#1a1d26'); st = M(STEEL, rough=0.5, metallic=0.5)
    tiers = [(7.0, 0, 18), (5.6, 18, 8), (4.0, 26, 6)]
    for (w, z0, h) in tiers:
        box((w, w, h), (0, 0, z0 + h / 2), conc if z0 % 2 == 0 else conc2); box((w + 0.5, w + 0.5, 0.4), (0, 0, z0 + h + 0.2), dark)
        for k in range(4): box((0.35, 0.35, h), (math.cos(k * math.pi / 2 + math.pi / 4) * w * 0.707, math.sin(k * math.pi / 2 + math.pi / 4) * w * 0.707, z0 + h / 2), dark)   # nurgaribid
        for side in range(4):
            a = side * math.pi / 2
            n = max(2, int(w / 1.6))
            for r in range(int(h / 2.2)):
                for c in range(n):
                    if random.random() < 0.45: continue
                    off = (c - (n - 1) / 2) * 1.6
                    box((0.7, 0.9, 0.06), (math.cos(a) * (w / 2 + 0.03) - math.sin(a) * off, math.sin(a) * (w / 2 + 0.03) + math.cos(a) * off, z0 + 1.3 + r * 2.2), lit, rot=(0, 0, a + math.pi / 2))
    box((2.0, 2.0, 1.5), (0, 0, 32.7), conc); cyl(0.1, 5, (0, 0, 35.5), st, verts=5); sphere(0.22, (0, 0, 38), M('#ff3030', emissive='#ff3030', strength=1.5), 6, 4)
    for z in (20.5, 28.5): box((1.6, 1.0, 0.8), (1.6, 1.4, z), st)   # katuseseadmed
    return export('c_skyscraper')

def c_billboard():
    reset(); st = M(STEEL, rough=0.5, metallic=0.4)
    for x in (-1.5, 1.5): cyl(0.12, 5, (x, 0, 2.5), st, verts=6)
    box((5, 0.15, 2.6), (0, 0, 5.8), M('#1a1a22')); box((4.7, 0.06, 2.3), (0, -0.1, 5.8), M('#ff4fa3', emissive='#ff4fa3', strength=0.6))
    box((3.2, 0.04, 0.5), (-0.4, -0.15, 6.2), M('#f0f0f0', emissive='#f0f0f0', strength=0.4)); box((2.0, 0.04, 0.3), (0.3, -0.15, 5.4), M('#40e0ff', emissive='#40e0ff', strength=0.6))
    for x in (-2, 0, 2): box((0.3, 0.3, 0.2), (x, -0.4, 7.2), st); box((0.24, 0.1, 0.1), (x, -0.55, 7.15), M('#fff2c0', emissive='#fff2c0', strength=1.2))
    return export('c_billboard')

def c_bin():
    reset(); st = M('#3a3f48'); lid = M('#2b2f36')
    lathe([(0.3, 0), (0.32, 0.1), (0.3, 0.9), (0.34, 0.95)], 10, (0, 0, 0), st); cyl(0.36, 0.1, (0, 0, 1.0), lid, verts=10); cyl(0.12, 0.2, (0, 0, 1.1), lid, verts=8)
    for k in range(10): box((0.02, 0.04, 0.85), (math.cos(k * 0.628) * 0.31, math.sin(k * 0.628) * 0.31, 0.5), lid, rot=(0, 0, k * 0.628))
    box((0.3, 0.02, 0.4), (0.2, -0.3, 0.75), M('#d8d8d0'), rot=(0.3, 0, 0.5))
    return export('c_bin')

def build_linn():
    for f in (c_facade, c_facade2, c_lamp, c_car, c_taxi, c_van, c_police, c_dumpster, c_gascan, c_hydrant, c_bench, c_tree, c_neon, c_subway, c_cone, c_kiosk, c_skyscraper, c_billboard, c_bin): f()
