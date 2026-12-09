"""Võlurikooli esemed (v_*). Kasutab blender/props.py tööriistu. python3 blender/props.py volur"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from props import *
import props as P

STONE = '#6a6a7c'; STONE_D = '#4a4a5a'; STONE_L = '#8a8a9c'; OAK = '#5a3a22'; OAK_L = '#8a5a30'; IRON = '#3a3a42'; GOLD = '#e0b64a'; CANDLE = '#f0e6c0'

def stone_blocks(w, h, d, loc, rows=5, seed=1, mats=None, front_only=True):
    """Kivimüüri paneel eraldi plokkidest (faasitud, väike nihe). w piki X, h üles, d paksus (Y)."""
    random.seed(seed); mats = mats or [M(STONE), M(STONE_D), M(STONE_L)]
    rh = h / rows; z = 0
    for r in range(rows):
        x = -w / 2 + (random.uniform(0, 0.3) if r % 2 else 0)
        while x < w / 2 - 0.05:
            bw = min(random.uniform(0.8, 1.6), w / 2 - x)
            bd = d + random.uniform(-0.05, 0.05)
            box((bw - 0.04, bd, rh - 0.04), (loc[0] + x + bw / 2, loc[1] + random.uniform(-0.03, 0.03), loc[2] + z + rh / 2), random.choice(mats), bevel=0.04)
            x += bw
        z += rh

def v_wall():
    reset()
    stone_blocks(4.0, 4.4, 0.5, (0, 0, 0), rows=4, seed=2)
    # rinnatis (crenellation) peal
    for k in range(4):
        box((0.7, 0.6, 0.6), (-1.5 + k * 1.0, 0, 4.7), M(STONE_D))
    box((4.2, 0.6, 0.16), (0, 0, 4.48), M(STONE_L))
    # ambrasuur
    box((0.18, 0.2, 1.0), (0.6, -0.27, 2.6), M('#101018'))
    box((0.4, 0.06, 1.2), (0.6, -0.29, 2.6), M(STONE_D))
    # sammal alt
    for k in range(3): ico(0.22, (random.uniform(-1.8, 1.8), -0.28, random.uniform(0.1, 0.6)), M('#4a7a3a'), sub=1, scale=(1.3, 0.4, 1), amp=0.05, freq=3, seed=k)
    return export('v_wall')

def v_window():
    reset()
    fr = M(STONE_L); glass = [M(c, rough=0.3, emissive=c, strength=0.6) for c in ('#d03030', '#3050d0', '#e0b030', '#30a050', '#8030c0')]
    lead = M('#1a1a1a')
    w, h = 1.4, 2.2
    # kaar-raam: jalad + kaar
    box((0.16, 0.2, h * 0.7), (-w / 2, 0, h * 0.35), fr); box((0.16, 0.2, h * 0.7), (w / 2, 0, h * 0.35), fr)
    n = 8
    for i in range(n):
        a0 = i / n * math.pi; a1 = (i + 1) / n * math.pi
        p0 = Vector((-math.cos(a0) * w / 2, 0, h * 0.7 + math.sin(a0) * w / 2)); p1 = Vector((-math.cos(a1) * w / 2, 0, h * 0.7 + math.sin(a1) * w / 2))
        seg(p0, p1, 0.09, fr, verts=6)
    box((w + 0.5, 0.24, 0.18), (0, 0, 0.0), fr)  # aknalaud
    # klaas: ruudud + kaare kolmnurgad
    random.seed(4); cw, ch = 0.3, 0.36
    for r in range(4):
        for c in range(4):
            x = -w / 2 + 0.15 + c * cw + cw / 2; z = 0.15 + r * ch + ch / 2
            box((cw - 0.03, 0.06, ch - 0.03), (x, 0.02, z), random.choice(glass))
    for i in range(4):
        x = -0.45 + i * 0.3; zz = 1.62 + math.sqrt(max(0, (w / 2) ** 2 - x * x)) * 0.5
        box((0.27, 0.06, zz - 1.55), (x, 0.02, (1.55 + zz) / 2), random.choice(glass))
    for c in range(5): box((0.03, 0.08, h), (-w / 2 + 0.15 + c * cw, 0.03, h / 2), lead)
    for r in range(5): box((w, 0.08, 0.03), (0, 0.03, 0.15 + r * ch), lead)
    return export('v_window')

def v_column():
    reset()
    st = M(STONE); sd = M(STONE_D); sl = M(STONE_L)
    box((1.6, 1.6, 0.35), (0, 0, 0.17), sd, bevel=0.04); box((1.3, 1.3, 0.2), (0, 0, 0.45), st, bevel=0.03)
    lathe([(0.55, 0.55), (0.6, 0.7), (0.52, 1.0), (0.52, 3.9), (0.6, 4.2), (0.7, 4.4)], 10, (0, 0, 0), st)
    for k in range(10):
        a = k / 10 * math.pi * 2; box((0.08, 0.06, 2.9), (math.cos(a) * 0.53, math.sin(a) * 0.53, 2.45), sd, rot=(0, 0, a))
    box((1.5, 1.5, 0.35), (0, 0, 4.6), sd, bevel=0.04)
    # gargoil: kükitav elukas tiibadega
    gb = M('#4a4a5a'); eye = M('#ff4040', emissive='#ff4040', strength=1.2)
    sphere(0.42, (0, -0.1, 5.15), gb, 10, 7, scale=(1, 1.2, 0.8)); sphere(0.32, (0, -0.5, 5.45), gb, 10, 7, scale=(1, 0.9, 0.9))
    for s in (-1, 1):
        cone(0.1, 0.35, (s * 0.15, -0.5, 5.75), gb, verts=5); sphere(0.07, (s * 0.13, -0.78, 5.5), eye, 6, 4)
        w = poly([(0, 0), (0.9, 0.5), (1.0, 0.1), (0.7, -0.1), (0.4, -0.3)], 0.05, (s * 0.3, 0.1, 5.3), gb, rot=(math.pi / 2, 0, s * 0.3 + (math.pi if s < 0 else 0)))
        box((0.16, 0.5, 0.16), (s * 0.28, -0.3, 4.9), gb)
    box((0.5, 0.1, 0.04), (0, -0.82, 5.3), M('#1a1a1a')); cone(0.05, 0.12, (-0.1, -0.83, 5.26), M(CANDLE), verts=4, rot=(math.pi, 0, 0)); cone(0.05, 0.12, (0.1, -0.83, 5.26), M(CANDLE), verts=4, rot=(math.pi, 0, 0))
    return export('v_column')

def v_bookshelf():
    reset(); random.seed(9)
    oak = M(OAK); oakl = M(OAK_L); cols = ['#8a2a2a', '#2a4a8a', '#4a7a2a', '#8a6a2a', '#6a2a8a', '#2a6a6a', '#a04a2a']
    W, H, D = 1.8, 3.0, 0.6
    box((0.08, D, H), (-W / 2, 0, H / 2), oak); box((0.08, D, H), (W / 2, 0, H / 2), oak); box((W, 0.05, H), (0, D / 2 - 0.03, H / 2), oak)
    for k in range(5): box((W, D, 0.06), (0, 0, 0.1 + k * 0.7), oakl)
    box((W + 0.1, D + 0.1, 0.12), (0, 0, H + 0.02), oak)
    for k in range(4):
        x = -W / 2 + 0.1; z0 = 0.13 + k * 0.7
        while x < W / 2 - 0.15:
            bw = random.uniform(0.09, 0.2); bh = random.uniform(0.38, 0.6); tilt = random.uniform(-0.15, 0.15) if random.random() < 0.2 else 0
            b = box((bw, D * 0.75, bh), (x + bw / 2, -0.02, z0 + bh / 2), M(random.choice(cols)), rot=(0, tilt, 0))
            box((bw * 0.6, 0.02, 0.05), (x + bw / 2, -D * 0.75 / 2 - 0.02, z0 + bh * 0.7), M(GOLD, rough=0.4, metallic=0.5))
            x += bw + 0.01
            if random.random() < 0.15: x += 0.12
    cyl(0.06, 0.4, (0.5, -0.1, 2.9 + 0.2), M(CANDLE), verts=6); sphere(0.16, (-0.6, -0.05, 3.25), M('#8a60ff', rough=0.3, emissive='#8a60ff', strength=0.6), 8, 6)
    return export('v_bookshelf')

def v_cauldron():
    reset()
    blk = M('#2a2a30', rough=0.6, metallic=0.3); grn = M('#60ff60', rough=0.3, emissive='#40ff40', strength=1.0); wood = M(OAK)
    lathe([(0.35, 0.35), (0.62, 0.6), (0.72, 0.95), (0.66, 1.2), (0.7, 1.3), (0.6, 1.32)], 12, (0, 0, 0), blk)
    cyl(0.6, 0.06, (0, 0, 1.25), grn, verts=12)
    for i in range(3):
        a = i / 3 * math.pi * 2 + 0.5; seg((math.cos(a) * 0.45, math.sin(a) * 0.45, 0.5), (math.cos(a) * 0.62, math.sin(a) * 0.62, 0.0), 0.06, blk, verts=5)
    torus(0.6, 0.05, (0, 0, 1.35), blk, seg=14, rseg=4)
    for s in (-1, 1): torus(0.12, 0.03, (s * 0.72, 0, 1.2), blk, rot=(0, math.pi / 2, 0), seg=8, rseg=4)
    random.seed(3)
    for i in range(6): sphere(random.uniform(0.05, 0.12), (random.uniform(-0.35, 0.35), random.uniform(-0.35, 0.35), 1.3 + random.uniform(0, 0.3)), grn, 6, 4)
    seg((0.3, -0.2, 1.3), (0.9, -0.6, 2.0), 0.03, wood, verts=5); sphere(0.1, (0.3, -0.2, 1.28), blk, 6, 4, scale=(1, 1, 0.5))
    for i in range(4): a = i * 1.6; seg((math.cos(a) * 0.9, math.sin(a) * 0.9, 0.05), (math.cos(a + 0.4) * 0.2, math.sin(a + 0.4) * 0.2, 0.35), 0.05, wood, verts=5)
    return export('v_cauldron')

def v_lectern():
    reset()
    oak = M(OAK); oakl = M(OAK_L); page = M('#f0e6c0'); gold = M(GOLD, rough=0.4, metallic=0.6)
    box((0.9, 0.9, 0.12), (0, 0, 0.06), oak, bevel=0.02); lathe([(0.3, 0.12), (0.18, 0.4), (0.16, 1.2), (0.3, 1.45)], 8, (0, 0, 0), oak)
    b = box((1.3, 0.9, 0.12), (0, 0, 1.55), oak, rot=(0.5, 0, 0)); b.location = (0, -0.1, 1.55)
    # raamat avatud
    for s in (-1, 1):
        pg = box((0.55, 0.75, 0.16), (s * 0.3, -0.05, 1.7), page, rot=(0.5, 0, 0)); pg.location = (s * 0.3, -0.15, 1.72)
        cv = box((0.58, 0.8, 0.04), (s * 0.3, -0.05, 1.6), M('#6a2a2a'), rot=(0.5, 0, 0)); cv.location = (s * 0.3, -0.19, 1.63)
    box((0.04, 0.6, 0.2), (0, -0.16, 1.74), gold, rot=(0.5, 0, 0))
    for r in range(4):
        for s in (-1, 1): box((0.4, 0.02, 0.01), (s * 0.3, -0.42 + r * 0.15, 1.9 - r * 0.08), M('#3a3a3a'), rot=(0.5, 0, 0))
    # kotkas
    sphere(0.14, (0, -0.55, 1.35), gold, 8, 6); cone(0.05, 0.14, (0, -0.72, 1.35), gold, verts=4, rot=(math.pi / 2, 0, 0))
    for s in (-1, 1): p = poly([(0, 0), (0.5, 0.25), (0.6, 0.0), (0.3, -0.15)], 0.03, (s * 0.1, -0.5, 1.3), gold, rot=(math.pi / 2, 0, s * 0.6 + (math.pi if s < 0 else 0)))
    return export('v_lectern')

def v_candelabra():
    reset()
    gold = M(GOLD, rough=0.4, metallic=0.6); c = M(CANDLE)
    lathe([(0.35, 0), (0.2, 0.1), (0.08, 0.3), (0.06, 1.5), (0.1, 1.6)], 8, (0, 0, 0), gold)
    for s in (-1, 0, 1):
        if s: seg((0, 0, 1.3), (s * 0.45, 0, 1.55), 0.035, gold, verts=6)
        x = s * 0.45; z = 1.55 if s else 1.6
        cyl(0.11, 0.04, (x, 0, z), gold, verts=8); cyl(0.06, 0.45, (x, 0, z + 0.24), c, verts=6); cyl(0.012, 0.08, (x, 0, z + 0.5), M('#1a1a1a'), verts=4)
    torus(0.09, 0.02, (0, 0, 0.9), gold, seg=10, rseg=4)
    return export('v_candelabra')

def v_tree():
    reset(); random.seed(21)
    bark = M('#4a3a2a'); bark2 = M('#3a2a1a'); leaf = M('#3a5a3a'); leaf2 = M('#2f4a2f'); eye = M('#ff4040', emissive='#ff4040', strength=1)
    t = lathe([(0.9, 0), (0.6, 0.6), (0.45, 1.6), (0.4, 2.6), (0.42, 3.2)], 9, (0, 0, 0), bark, twist=0.25); jitter(t, 0.05, 1)
    for k in range(5):
        a = k / 5 * math.pi * 2; seg((math.cos(a) * 0.5, math.sin(a) * 0.5, 0.3), (math.cos(a) * 1.5, math.sin(a) * 1.5, -0.05), 0.16, bark2, verts=6, r2=0.08)
    def branch(p, d, r, depth):
        if depth == 0 or r < 0.05: return
        q = p + d
        seg(p, q, r, bark if depth % 2 else bark2, verts=6, r2=r * 0.6)
        if depth <= 2:
            for i in range(random.randint(2, 3)): ico(random.uniform(0.35, 0.6), q + Vector((random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3), random.uniform(0, 0.3))), leaf if i % 2 else leaf2, sub=1, amp=0.1, freq=2, seed=i)
        for i in range(2):
            nd = Vector((d.x * random.uniform(0.3, 1.1) + random.uniform(-0.8, 0.8), d.y * random.uniform(0.3, 1.1) + random.uniform(-0.8, 0.8), d.z * random.uniform(0.5, 0.9)))
            nd.normalize(); nd *= d.length * 0.75
            branch(q, nd, r * 0.6, depth - 1)
    for k in range(4):
        a = k / 4 * math.pi * 2 + 0.4; branch(Vector((0, 0, 3.0)), Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, 1.2)), 0.26, 4)
    # nägu tüvel
    sphere(0.09, (-0.16, -0.42, 2.0), eye, 6, 4); sphere(0.09, (0.16, -0.42, 2.0), eye, 6, 4); box((0.4, 0.1, 0.08), (0, -0.44, 1.7), bark2)
    return export('v_tree')

def v_armor():
    reset()
    st = M('#8a8f9c', rough=0.4, metallic=0.6); sd = M('#5a5f6a', rough=0.45, metallic=0.6); red = M('#8a1a1a'); oak = M(OAK)
    box((1.2, 1.2, 0.2), (0, 0, 0.1), M(STONE_D), bevel=0.03)
    for s in (-1, 1): box((0.28, 0.32, 0.9), (s * 0.22, 0, 0.65), sd, bevel=0.03); box((0.34, 0.38, 0.14), (s * 0.22, 0, 0.18), st)
    box((0.9, 0.55, 1.1), (0, 0, 1.65), st, bevel=0.06); box((0.7, 0.2, 0.6), (0, -0.3, 1.75), sd)
    for s in (-1, 1):
        sphere(0.3, (s * 0.58, 0, 2.15), st, 8, 6); box((0.22, 0.26, 0.8), (s * 0.62, 0, 1.55), sd, bevel=0.03); box((0.26, 0.3, 0.26), (s * 0.62, 0, 1.05), st)
    box((0.9, 0.5, 0.2), (0, 0, 1.05), sd)
    lathe([(0.32, 2.25), (0.36, 2.5), (0.34, 2.8), (0.2, 2.98)], 10, (0, 0, 0), st)
    box((0.5, 0.2, 0.12), (0, -0.3, 2.55), sd); box((0.4, 0.22, 0.03), (0, -0.32, 2.45), M('#101018'))
    for k in range(6): box((0.05, 0.28, 0.2), (-0.15 + k * 0.06, -0.2, 3.1), red, rot=(0, 0.2 - k * 0.08, 0))
    cyl(0.04, 3.4, (0.95, -0.1, 1.7), oak, verts=6); poly([(0, 0), (0.35, 0.25), (0.5, 0), (0.35, -0.5), (0, -0.4)], 0.03, (0.95, -0.12, 3.2), st, rot=(math.pi / 2, 0, 0))
    return export('v_armor')

def v_door():
    reset()
    oak = M(OAK); iron = M(IRON, rough=0.5, metallic=0.5); st = M(STONE_L); sd = M(STONE_D)
    W, H = 2.6, 3.4
    # kivikaar
    for s in (-1, 1): stone_blocks(0.6, H * 0.72, 0.5, (s * (W / 2 + 0.3) - 0.3, 0, 0), rows=4, seed=3 + s)
    n = 9
    for i in range(n):
        a0 = i / n * math.pi; a1 = (i + 1) / n * math.pi
        c0 = Vector((-math.cos(a0) * (W / 2 + 0.3), 0, H * 0.72 + math.sin(a0) * (W / 2 + 0.3))); c1 = Vector((-math.cos(a1) * (W / 2 + 0.3), 0, H * 0.72 + math.sin(a1) * (W / 2 + 0.3)))
        b = seg(c0, c1, 0.3, st if i % 2 else sd, verts=4)
    # uks: lauad + kaar
    for k in range(6): box((W / 6 - 0.03, 0.18, H * 0.72), (-W / 2 + W / 12 + k * W / 6, 0.1, H * 0.36), oak if k % 2 else M(OAK_L))
    for i in range(7):
        a0 = i / 7 * math.pi; a1 = (i + 1) / 7 * math.pi
        seg(Vector((-math.cos(a0) * W / 2, 0.1, H * 0.72 + math.sin(a0) * W / 2 * 0.98)), Vector((-math.cos(a1) * W / 2, 0.1, H * 0.72 + math.sin(a1) * W / 2 * 0.98)), 0.16, oak, verts=4)
    box((W * 0.9, 0.06, 0.16), (0, -0.02, 1.0), iron); box((W * 0.9, 0.06, 0.16), (0, -0.02, 2.2), iron)
    for x in (-1.0, -0.5, 0, 0.5, 1.0):
        for z in (1.0, 2.2): sphere(0.06, (x, -0.06, z), iron, 6, 4)
    torus(0.18, 0.03, (0.5, -0.08, 1.6), iron, rot=(math.pi / 2, 0, 0), seg=10, rseg=4); sphere(0.1, (0.5, -0.08, 1.78), iron, 6, 4)
    box((W + 1.4, 0.6, 0.3), (0, 0, H * 0.72 + W / 2 + 0.55), sd)
    return export('v_door')

def v_tower():
    reset(); random.seed(6)
    st = M(STONE); sd = M(STONE_D); roof = M('#2a2a4a'); win = M('#ffd070', emissive='#ffb040', strength=0.8)
    lathe([(2.6, 0), (2.4, 3), (2.3, 9), (2.3, 12), (2.9, 12.6), (2.9, 13.2)], 12, (0, 0, 0), st)
    for z in (3, 6, 9): torus(2.36, 0.08, (0, 0, z), sd, seg=12, rseg=4)
    for k in range(8): box((0.9, 0.6, 0.7), (math.cos(k / 8 * 6.28) * 2.7, math.sin(k / 8 * 6.28) * 2.7, 13.5), sd, rot=(0, 0, k / 8 * 6.28))
    cone(2.9, 4.5, (0, 0, 15.7), roof, verts=12); cyl(0.05, 2, (0, 0, 18.7), sd, verts=4); box((0.9, 0.05, 0.5), (0.45, 0, 19.4), M('#8a1a1a'))
    for k in range(5):
        a = random.uniform(0, 6.28); z = random.uniform(3, 11); box((0.6, 0.3, 1.0), (math.cos(a) * 2.35, math.sin(a) * 2.35, z), win, rot=(0, 0, a)); box((0.8, 0.2, 0.15), (math.cos(a) * 2.4, math.sin(a) * 2.4, z - 0.6), sd, rot=(0, 0, a))
    return export('v_tower')

def v_bench():
    reset()
    st = M(STONE_L); sd = M(STONE_D)
    box((2.2, 0.7, 0.16), (0, 0, 0.6), st, bevel=0.02); box((0.3, 0.6, 0.55), (-0.85, 0, 0.27), sd); box((0.3, 0.6, 0.55), (0.85, 0, 0.27), sd)
    box((2.0, 0.2, 0.5), (0, 0.32, 0.95), st); cyl(0.06, 0.3, (0.6, 0.1, 0.83), M(CANDLE), verts=6); box((0.3, 0.2, 0.06), (-0.5, 0, 0.71), M('#6a2a2a'))
    return export('v_bench')

def v_statue():
    reset()
    st = M(STONE_L); sd = M(STONE_D); eye = M('#ffd070', emissive='#ffb040', strength=0.7)
    box((1.0, 1.0, 0.3), (0, 0, 0.15), sd, bevel=0.03); lathe([(0.35, 0.3), (0.28, 0.6), (0.28, 1.5), (0.4, 1.7)], 8, (0, 0, 0), st)
    sphere(0.35, (0, 0, 2.1), st, 10, 7, scale=(1, 0.9, 1.3)); sphere(0.28, (0, -0.05, 2.65), st, 10, 7)
    for s in (-1, 1): sphere(0.09, (s * 0.12, -0.24, 2.7), eye, 6, 4); cone(0.06, 0.2, (s * 0.15, -0.05, 2.9), st, verts=4)
    cone(0.05, 0.15, (0, -0.3, 2.6), sd, verts=4, rot=(math.pi / 2, 0, 0))
    for s in (-1, 1): w = poly([(0, 0), (0.35, 0.5), (0.3, 0.9), (0.1, 0.7)], 0.08, (s * 0.3, 0.05, 1.85), st, rot=(math.pi / 2, 0, s * 0.2 + (math.pi if s < 0 else 0)))
    return export('v_statue')

def v_gate():
    reset()
    st = M(STONE_L); sd = M(STONE_D); iron = M(IRON, rough=0.5, metallic=0.5)
    for s in (-1, 1): stone_blocks(0.7, 3.4, 0.6, (s * 1.65 - 0.35, 0, 0), rows=5, seed=8 + s)
    box((4.0, 0.7, 0.5), (0, 0, 3.6), sd); box((3.8, 0.75, 0.16), (0, 0, 3.9), st)
    for k in range(6): cyl(0.05, 3.2, (-1.05 + k * 0.42, 0, 1.6), iron, verts=6)
    for z in (0.6, 1.4, 2.2, 3.0): box((2.3, 0.1, 0.06), (0, 0, z), iron)
    for k in range(6): cone(0.06, 0.2, (-1.05 + k * 0.42, 0, 0.1), iron, verts=4, rot=(math.pi, 0, 0))
    return export('v_gate')

def v_brazier():
    reset()
    iron = M('#2a2a30', rough=0.55, metallic=0.4); coal = M('#ff6020', emissive='#ff4010', strength=0.8)
    lathe([(0.5, 0), (0.25, 0.1), (0.12, 0.3), (0.12, 1.1), (0.4, 1.25), (0.62, 1.4), (0.66, 1.55), (0.58, 1.6)], 10, (0, 0, 0), iron)
    for i in range(3): a = i / 3 * math.pi * 2; seg((math.cos(a) * 0.4, math.sin(a) * 0.4, 0.05), (math.cos(a) * 0.12, math.sin(a) * 0.12, 0.5), 0.04, iron, verts=5)
    random.seed(2)
    for i in range(7): ico(random.uniform(0.1, 0.18), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3), 1.5 + random.uniform(0, 0.15)), coal, sub=1)
    return export('v_brazier')

def v_potions():
    reset(); random.seed(5)
    for i, (c, x, z) in enumerate([('#8a60ff', -0.3, 0), ('#40ff60', 0.15, 0), ('#ff4fa3', 0.45, 0), ('#40e0ff', -0.05, 0.25)]):
        g = M(c, rough=0.25, emissive=c, strength=0.5)
        lathe([(0.12, 0), (0.2, 0.15), (0.2, 0.35), (0.07, 0.5), (0.07, 0.62)], 8, (x, z, 0), g); cyl(0.06, 0.08, (x, z, 0.66), M(OAK), verts=6)
    return export('v_potions')

def build_volur():
    for f in (v_wall, v_window, v_column, v_bookshelf, v_cauldron, v_lectern, v_candelabra, v_tree, v_armor, v_door, v_tower, v_bench, v_statue, v_gate, v_brazier, v_potions): f()
