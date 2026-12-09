"""Farmi esemed (f_*). python3 blender/props.py farm"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from props import *

RED = '#a8382a'; RED_D = '#7a2418'; WOOD = '#8a6a4a'; WOOD_D = '#5a3a2a'; HAY = '#d8b850'; HAY_D = '#b89a3a'; CREAM = '#f0e6c0'; IRON = '#4a4e58'
def f_barnwall():
    """Punane laudasein 4×4×0.5, valge raam, luugiaken, sepis."""
    reset(); random.seed(2)
    red = M(RED); rd = M(RED_D); cream = M(CREAM)
    for k in range(8): box((0.5 - 0.03, 0.5, 4.0), (-1.75 + k * 0.5, 0, 2.0), red if k % 3 else rd)
    box((4.1, 0.6, 0.16), (0, 0, 0.08), M(WOOD_D)); box((4.2, 0.62, 0.2), (0, 0, 4.05), M(WOOD_D))
    box((4.0, 0.08, 0.16), (0, -0.28, 3.75), cream); box((4.0, 0.08, 0.16), (0, -0.28, 0.9), cream); box((0.16, 0.08, 3.6), (-1.92, -0.28, 2.0), cream); box((0.16, 0.08, 3.6), (1.92, -0.28, 2.0), cream)
    # luugiaken
    box((1.1, 0.06, 1.1), (0.5, -0.27, 2.4), M('#fff0b0', emissive='#ffe090', strength=0.6)); box((1.25, 0.1, 0.1), (0.5, -0.3, 2.4), cream); box((0.1, 0.1, 1.25), (0.5, -0.3, 2.4), cream); box((1.3, 0.1, 0.12), (0.5, -0.3, 1.8), cream); box((1.3, 0.1, 0.12), (0.5, -0.3, 3.0), cream)
    box((0.35, 0.1, 1.2), (-0.35, -0.3, 2.4), rd); box((0.35, 0.1, 1.2), (1.35, -0.3, 2.4), rd)
    # X-diagonaalid vasakul
    seg((-1.85, -0.28, 1.0), (-0.4, -0.28, 3.6), 0.05, cream, verts=4); seg((-0.4, -0.28, 1.0), (-1.85, -0.28, 3.6), 0.05, cream, verts=4)
    # hobuseraud + rehatäis
    torus(0.16, 0.035, (1.4, -0.32, 3.4), M(IRON), rot=(math.pi / 2, 0, 0), seg=10, rseg=4)
    for k in range(3): ico(0.2, (random.uniform(-1.6, 1.6), -0.3, 0.2), M('#8fb040'), sub=1, scale=(1.4, 0.5, 1), amp=0.05, freq=3, seed=k)
    return export('f_barnwall')

def f_haystack():
    """Heinapallid seinaks 4×4: 2×2 kuubikut rihmadega + lahtine hein."""
    reset(); random.seed(3)
    hay = M(HAY); hd = M(HAY_D); rope = M('#8a6a2a')
    for j in range(2):
        for i in range(2):
            px = (i - 0.5) * 2; py = (i - 0.5) * 0.25 if j else 0; pz = 1 + j * 2; a = (i + j) * 0.12
            b = box((1.9, 1.9, 1.9), (px, py, pz), hay if (i + j) % 2 else hd, rot=(0, 0, a), bevel=0.06)
            for dz in (-0.35, 0.4): box((1.96, 1.96, 0.12), (px, py, pz + dz), rope, rot=(0, 0, a))
    for k in range(40):
        a = random.uniform(0, 6.28); x = random.uniform(-2, 2); z = random.uniform(0.1, 4.2)
        box((0.02, 0.02, 0.35), (x, random.choice([-1.02, 1.02]), z), hd, rot=(random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), 0))
    box((0.5, 0.2, 0.6), (0.6, -0.3, 4.1), M(WOOD_D))
    return export('f_haystack')

def f_haybale():
    reset(); random.seed(4)
    hay = M(HAY); rope = M('#8a6a2a')
    box((1.9, 1.4, 1.4), (0, 0, 0.7), hay, bevel=0.08)
    for x in (-0.55, 0.55): box((0.12, 1.46, 1.46), (x, 0, 0.7), rope)
    for k in range(30): box((0.02, 0.02, 0.3), (random.uniform(-0.9, 0.9), random.choice([-0.72, 0.72]), random.uniform(0.1, 1.3)), M(HAY_D), rot=(random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7), 0))
    return export('f_haybale')

def f_fence():
    reset(); wood = M('#d8c8a0'); wd = M('#a89a70')
    for x in (-1.8, 0, 1.8): cyl(0.1, 1.25, (x, 0, 0.62), wd, verts=6); cone(0.1, 0.15, (x, 0, 1.3), wd, verts=6)
    for z in (0.5, 0.95): box((3.9, 0.06, 0.14), (0, 0, z), wood)
    return export('f_fence')

def f_tractor():
    reset()
    red = M('#d8402a', rough=0.4); rd = M('#8a2418'); blk = M('#2a2a2a'); tire = M('#1a1a1a'); st = M('#8a8f9c', rough=0.4, metallic=0.5); gl = M('#9fd8ff', rough=0.1, metallic=0.1)
    box((2.2, 1.3, 1.1), (0.2, 0, 1.35), red, bevel=0.05); box((1.2, 1.0, 0.6), (0.9, 0, 1.6), red, bevel=0.04); box((2.3, 0.3, 1.5), (0.2, 0, 0.75), rd)
    box((1.1, 1.3, 1.2), (-0.7, 0, 2.5), blk); box((1.0, 1.32, 0.8), (-0.7, 0, 2.55), gl); box((1.2, 1.4, 0.12), (-0.7, 0, 3.15), red)
    cyl(0.09, 1.3, (0.8, 0.35, 2.5), blk, verts=7); cyl(0.12, 0.2, (0.8, 0.35, 3.2), blk, verts=7)
    box((0.7, 0.5, 0.7), (0.9, 0, 1.0), st); cyl(0.3, 0.1, (1.35, 0, 1.4), blk, verts=10, rot=(0, math.pi / 2, 0))
    for (x, y) in ((1.3, 0.9), (1.3, -0.9)):
        cyl(0.9, 0.55, (-0.9 if False else x - 2.2, y, 0.9), tire, verts=14, rot=(math.pi / 2, 0, 0)); cyl(0.42, 0.57, (x - 2.2, y, 0.9), red, verts=10, rot=(math.pi / 2, 0, 0))
        for k in range(10): box((0.16, 0.16, 0.56), (x - 2.2 + math.cos(k * 0.628) * 0.85, y, 0.9 + math.sin(k * 0.628) * 0.85), tire, rot=(0, k * 0.628, 0))
    for (x, y) in ((1.3, 0.8), (1.3, -0.8)):
        cyl(0.5, 0.4, (x, y, 0.5), tire, verts=12, rot=(math.pi / 2, 0, 0)); cyl(0.22, 0.42, (x, y, 0.5), red, verts=8, rot=(math.pi / 2, 0, 0))
    for y in (-0.45, 0.45): box((0.1, 0.3, 0.2), (1.52, y, 1.5), M('#fff0a0', emissive='#fff0a0', strength=0.9))
    box((0.5, 0.5, 0.15), (-0.7, 0, 1.9), blk); box((0.5, 0.15, 0.5), (-0.7, 0.35, 2.2), blk)
    return export('f_tractor')

def f_tree():
    reset(); random.seed(5)
    bark = M('#6a4a2a'); leaf = M('#3f8a3a'); leaf2 = M('#4a9a44'); apple = M('#e03030')
    t = lathe([(0.5, 0), (0.32, 0.5), (0.26, 1.8), (0.2, 2.6)], 8, (0, 0, 0), bark); jitter(t, 0.03, 1)
    for i in range(4):
        a = i / 4 * math.pi * 2 + 0.3; seg((0, 0, 2.2), (math.cos(a) * 1.1, math.sin(a) * 1.1, 3.2), 0.1, bark, verts=6, r2=0.05)
    ico(1.7, (0, 0, 3.6), leaf, sub=2, amp=0.25, freq=1.6, seed=1); ico(1.1, (0.8, 0.5, 4.2), leaf2, sub=1, amp=0.2, freq=2, seed=2); ico(1.0, (-0.9, -0.4, 3.2), leaf2, sub=1, amp=0.2, freq=2, seed=3); ico(0.9, (0.2, -1.0, 4.4), leaf, sub=1, amp=0.2, freq=2, seed=4)
    for i in range(9):
        a = random.uniform(0, 6.28); r = random.uniform(1.1, 1.7); sphere(0.16, (math.cos(a) * r, math.sin(a) * r, 3.4 + random.uniform(-0.8, 0.9)), apple, 7, 5)
    for i in range(3): sphere(0.15, (random.uniform(-1.4, 1.4), random.uniform(-1.4, 1.4), 0.14), apple, 7, 5)
    return export('f_tree')

def f_well():
    reset()
    stone = [M('#8a8d99'), M('#6a6d79'), M('#a0a3af')]; wood = M(WOOD_D); water = M('#1a3a6a', rough=0.2); roof = M(RED_D)
    random.seed(6)
    for r in range(3):
        for k in range(10):
            a = k / 10 * math.pi * 2 + (r % 2) * 0.31; box((0.5, 0.35, 0.34), (math.cos(a) * 0.82, math.sin(a) * 0.82, 0.17 + r * 0.34), random.choice(stone), rot=(0, 0, a), bevel=0.03)
    cyl(0.7, 0.1, (0, 0, 0.95), water, verts=12)
    for x in (-0.85, 0.85): box((0.14, 0.14, 2.0), (x, 0, 1.8), wood)
    cyl(0.07, 1.9, (0, 0, 2.5), wood, verts=6, rot=(0, math.pi / 2, 0)); box((0.3, 0.06, 0.06), (1.0, 0, 2.5), wood); box((0.06, 0.06, 0.3), (1.15, 0, 2.62), wood)
    seg((0, 0, 2.45), (0, 0, 1.6), 0.02, M('#d8c090'), verts=4); lathe([(0.12, 1.4), (0.16, 1.5), (0.16, 1.75), (0.14, 1.78)], 8, (0, 0, 0), M('#8a8f9c', rough=0.4, metallic=0.5))
    for s in (-1, 1): b = box((2.4, 0.9, 0.08), (0, s * 0.45, 3.25), roof, rot=(s * 0.7, 0, 0)); b.location = (0, s * 0.42, 3.15)
    box((2.5, 0.1, 0.1), (0, 0, 3.45), wood)
    return export('f_well')

def f_scarecrow():
    reset()
    wood = M(WOOD_D); shirt = M('#4a6ad0'); pants = M('#8a6a3a'); hay = M(HAY); pumpkin = M('#e0a050'); pd = M('#c08030')
    cyl(0.08, 2.6, (0, 0, 1.3), wood, verts=6); box((1.8, 0.1, 0.1), (0, 0, 2.0), wood)
    box((0.7, 0.4, 0.9), (0, 0, 1.9), shirt); box((0.55, 0.35, 0.7), (0, 0, 1.1), pants)
    for s in (-1, 1): box((0.9, 0.3, 0.3), (s * 0.75, 0, 2.0), shirt); box((0.5, 0.14, 0.34), (s * 1.25, 0, 2.0), hay)
    for k in range(6): box((0.03, 0.03, 0.35), (random.uniform(-0.2, 0.2), random.uniform(-0.15, 0.15), 0.65), hay, rot=(random.uniform(-0.4, 0.4), random.uniform(-0.4, 0.4), 0))
    lathe([(0.2, 2.35), (0.42, 2.5), (0.45, 2.75), (0.4, 2.95), (0.15, 3.05)], 10, (0, 0, 0), pumpkin)
    for k in range(8): box((0.04, 0.05, 0.6), (math.cos(k * 0.785) * 0.42, math.sin(k * 0.785) * 0.42, 2.72), pd, rot=(0, 0, k * 0.785))
    cyl(0.05, 0.2, (0, 0, 3.12), M('#3a6a2a'), verts=5)
    for s in (-1, 1): poly([(0, 0), (0.2, 0.2), (-0.2, 0.2)], 0.05, (s * 0.15, -0.44, 2.72), M('#3a1a0a'), rot=(math.pi / 2, 0, 0))
    box((0.4, 0.05, 0.08), (0, -0.45, 2.5), M('#3a1a0a'))
    cone(0.45, 0.35, (0, 0, 3.2), hay, verts=8); cyl(0.55, 0.05, (0, 0, 3.05), hay, verts=10)
    sphere(0.08, (0.55, 0, 2.05), M('#1a1a1a'), 6, 4); cone(0.04, 0.12, (0.62, 0, 2.05), M('#f0b040'), verts=4, rot=(0, math.pi / 2, 0))
    return export('f_scarecrow')

def f_lamp():
    reset(); wood = M(WOOD_D); blk = M('#2a2a2a')
    cyl(0.09, 2.8, (0, 0, 1.4), wood, verts=6); box((0.5, 0.08, 0.35), (0, 0, 2.7), wood)
    box((0.4, 0.06, 0.06), (0, 0, 2.55), blk); box((0.36, 0.52, 0.36), (0, 0, 3.0), blk); box((0.3, 0.44, 0.44), (0, 0, 3.0), M('#ffd080', emissive='#ffc060', strength=0.9))
    for k in range(4): box((0.06, 0.06, 0.55), (math.cos(k * 1.57 + 0.78) * 0.22, math.sin(k * 1.57 + 0.78) * 0.22, 3.0), blk)
    cone(0.3, 0.2, (0, 0, 3.36), blk, verts=4); cyl(0.04, 0.12, (0, 0, 3.5), blk, verts=4)
    return export('f_lamp')

def f_trough():
    reset(); wood = M(WOOD); wd = M(WOOD_D); water = M('#3f8fd0', rough=0.15, metallic=0.2); st = M('#8a8f9c', rough=0.4, metallic=0.5)
    box((2.3, 1.0, 0.7), (0, 0, 0.35), wood); box((2.1, 0.8, 0.1), (0, 0, 0.62), water)
    for x in (-1.1, 1.1): box((0.12, 1.04, 0.74), (x, 0, 0.37), wd)
    for y in (-0.5, 0.5): box((2.34, 0.08, 0.1), (0, y, 0.7), wd)
    cyl(0.06, 1.4, (1.3, 0.2, 0.7), st, verts=6); box((0.4, 0.06, 0.06), (1.3, 0.0, 1.4), st); box((0.3, 0.4, 0.3), (-1.5, 0.2, 0.2), st); cyl(0.14, 0.16, (-1.5, 0.2, 0.55), st, verts=8)
    return export('f_trough')

def f_corn():
    reset(); random.seed(7)
    stalk = M('#6fa030'); leaf = M('#7fb040'); cob = M('#e8d060'); silk = M('#c8a040')
    for i in range(9):
        cx = random.uniform(-1.5, 1.5); cy = random.uniform(-1.5, 1.5); h = random.uniform(2.0, 2.6)
        cyl(0.05, h, (cx, cy, h / 2), stalk, verts=5)
        for k in range(4):
            a = random.uniform(0, 6.28); z = 0.6 + k * 0.5
            l = poly([(0, -0.05), (0.5, -0.12), (0.9, 0), (0.5, 0.12), (0, 0.05)], 0.02, (cx, cy, z), leaf, rot=(random.uniform(-0.2, 0.2), -0.5, a))
        cyl(0.09, 0.4, (cx + 0.1, cy, 1.4), cob, verts=6); box((0.05, 0.05, 0.2), (cx + 0.1, cy, 1.7), silk)
        cone(0.06, 0.3, (cx, cy, h + 0.1), silk, verts=4)
    return export('f_corn')

def f_pumpkin():
    reset(); p = M('#e87020'); pd = M('#c05a10')
    lathe([(0.15, 0), (0.45, 0.1), (0.52, 0.3), (0.45, 0.55), (0.18, 0.62)], 10, (0, 0, 0), p)
    for k in range(8): box((0.05, 0.06, 0.55), (math.cos(k * 0.785) * 0.48, math.sin(k * 0.785) * 0.48, 0.3), pd, rot=(0, 0, k * 0.785))
    cyl(0.05, 0.25, (0, 0, 0.7), M('#3a6a2a'), verts=5, rot=(0.3, 0, 0))
    return export('f_pumpkin')

def f_gascan():
    reset(); red = M('#d82a2a'); rd = M('#8a1a1a'); st = M('#8a8f9c', rough=0.4, metallic=0.5)
    box((0.9, 0.55, 1.1), (0, 0, 0.55), red, bevel=0.04); box((0.94, 0.08, 0.08), (0, -0.28, 0.3), rd); box((0.94, 0.08, 0.08), (0, -0.28, 0.85), rd)
    box((0.5, 0.15, 0.2), (0, 0, 1.18), rd); cyl(0.08, 0.35, (0.3, 0, 1.25), st, verts=6); cyl(0.07, 0.3, (0.3, 0, 1.4), st, verts=6, rot=(0, 0.9, 0))
    box((0.6, 0.06, 0.3), (0, -0.3, 0.6), M('#fff0a0', emissive='#fff0a0', strength=0.3)); box((0.4, 0.06, 0.1), (0, -0.31, 0.6), M('#1a1a1a'))
    return export('f_gascan')

def f_windmill():
    reset(); wall = M('#e8dcc0'); roof = M(RED_D); wood = M(WOOD_D); sail = M('#efe6d0')
    lathe([(1.9, 0), (1.5, 6), (1.3, 9), (1.5, 9.4)], 8, (0, 0, 0), wall); cone(1.7, 1.8, (0, 0, 10.3), roof, verts=8)
    box((0.7, 0.2, 1.3), (0, -1.65, 1.2), wood); box((0.5, 0.2, 0.6), (0, -1.5, 6.5), M('#3a3a5a'))
    for z in (3, 6): torus(1.65 - z * 0.03, 0.06, (0, 0, z), wood, seg=8, rseg=4)
    cyl(0.12, 1.2, (0, -1.4, 8.6), wood, verts=6, rot=(math.pi / 2, 0, 0))
    return export('f_windmill')

def f_sails():
    reset(); wood = M(WOOD_D); sail = M('#efe6d0')
    cyl(0.16, 0.5, (0, 0, 0), M(IRON), verts=8, rot=(math.pi / 2, 0, 0))
    for k in range(4):
        a = k * math.pi / 2
        box((0.14, 0.14, 3.6), (0, 0, 0), wood, rot=(0, a, 0))
        # lattice sail on one side of the arm
        sx, sz = math.sin(a), math.cos(a)
        cx, cz = math.cos(a), -math.sin(a)
        box((0.9, 0.05, 2.6), (sx * 2.1 + cx * 0.5, 0, sz * 2.1 + cz * 0.5), sail, rot=(0, a, 0))
        for j in range(4):
            d = 1.0 + j * 0.7
            box((0.9, 0.08, 0.07), (sx * d + cx * 0.5, 0.03, sz * d + cz * 0.5), wood, rot=(0, a, 0))
    return export('f_sails')

def f_silo():
    reset(); st = M('#c0c8d0', rough=0.45, metallic=0.4); sd = M('#8a8f9c'); red = M(RED)
    lathe([(2.2, 0), (2.2, 10), (2.0, 10.3)], 12, (0, 0, 0), st)
    for k in range(5): torus(2.25, 0.07, (0, 0, 1 + k * 2), sd, seg=12, rseg=4)
    sphere(2.2, (0, 0, 10.2), red, 12, 6, scale=(1, 1, 0.55)); cyl(0.05, 1.5, (0, 0, 11.5), sd, verts=4)
    for z in range(7): box((0.08, 0.5, 0.06), (2.28, 0, 0.6 + z * 1.4), sd)
    box((0.1, 0.1, 9.5), (2.3, 0.25, 4.8), sd); box((0.1, 0.1, 9.5), (2.3, -0.25, 4.8), sd)
    return export('f_silo')

def f_barn():
    reset(); random.seed(8)
    red = M(RED); rd = M(RED_D); cream = M(CREAM); roof = M('#6a3a2a'); rf2 = M('#7a4a3a')
    for k in range(18): box((0.5 - 0.03, 7, 6), (-4.25 + k * 0.5, 0, 3), red if k % 3 else rd)
    box((10.2, 5.2, 1.2), (0, 0, 6.6), rd); box((10.2, 2.8, 1.2), (0, 0, 7.8), rd); box((10.2, 0.9, 0.9), (0, 0, 8.75), rd)
    for s in (-1, 1): box((10.6, 5.0, 0.22), (0, s * 1.95, 7.55), roof if s > 0 else rf2, rot=(-s * 0.67, 0, 0))
    box((10.7, 0.3, 0.2), (0, 0, 9.1), M(WOOD_D))
    box((3, 0.2, 3.2), (0, -3.55, 1.6), M(WOOD_D)); box((1.4, 0.3, 3.0), (-0.72, -3.6, 1.6), red); box((1.4, 0.3, 3.0), (0.72, -3.6, 1.6), red)
    seg((-1.35, -3.78, 0.3), (-0.1, -3.78, 2.9), 0.05, cream, verts=4); seg((0.1, -3.78, 0.3), (1.35, -3.78, 2.9), 0.05, cream, verts=4)
    box((1.2, 0.1, 1.2), (0, -3.55, 4.8), M('#1a1a1a')); box((1.4, 0.12, 0.12), (0, -3.6, 4.2), cream); box((1.4, 0.12, 0.12), (0, -3.6, 5.4), cream)
    for x in (-3, 3): box((1.0, 0.06, 1.0), (x, -3.55, 4.2), M('#fff0b0', emissive='#ffe090', strength=0.5)); box((1.15, 0.1, 0.1), (x, -3.58, 4.2), cream); box((0.1, 0.1, 1.15), (x, -3.58, 4.2), cream)
    box((9, 0.3, 0.3), (0, -3.6, 0.15), M(WOOD_D))
    box((0.4, 0.4, 0.12), (3, 0, 9.25), M(IRON)); cone(0.05, 0.6, (3, 0, 9.6), M(IRON), verts=4); box((0.6, 0.04, 0.3), (3.3, 0, 9.8), M(IRON))
    return export('f_barn')

def f_birdhouse():
    reset(); wood = M(WOOD); wd = M(WOOD_D); roof = M(RED_D)
    cyl(0.14, 4.4, (0, 0, 2.2), wd, verts=7); box((0.9, 0.9, 0.85), (0, 0, 4.6), wood, bevel=0.03)
    for s in (-1, 1): box((1.1, 0.7, 0.06), (0, s * 0.28, 5.2), roof, rot=(-s * 0.7, 0, 0))
    cyl(0.16, 0.06, (0, -0.46, 4.7), M('#111111'), verts=10, rot=(math.pi / 2, 0, 0)); cyl(0.03, 0.3, (0, -0.55, 4.4), wd, verts=4, rot=(math.pi / 2, 0, 0))
    sphere(0.1, (0.2, -0.6, 4.5), M('#4a6ad0'), 7, 5); cone(0.03, 0.08, (0.2, -0.72, 4.5), M('#f0b040'), verts=4, rot=(math.pi / 2, 0, 0))
    return export('f_birdhouse')

def f_wheelbarrow():
    reset(); st = M('#4a7a4a', rough=0.5, metallic=0.2); wood = M(WOOD_D); tire = M('#1a1a1a')
    lathe([(0.2, 0.35), (0.5, 0.45), (0.6, 0.85), (0.55, 0.9)], 8, (0, 0, 0), st); b = bpy.context.object; b.scale = (1.4, 1, 1); bpy.ops.object.transform_apply(scale=True)
    cyl(0.28, 0.14, (0.85, 0, 0.3), tire, verts=10, rot=(math.pi / 2, 0, 0)); cyl(0.1, 0.16, (0.85, 0, 0.3), st, verts=6, rot=(math.pi / 2, 0, 0))
    for s in (-1, 1): seg((0.85, s * 0.2, 0.3), (-1.2, s * 0.35, 0.75), 0.04, wood, verts=5); box((0.08, 0.08, 0.35), (-0.5, s * 0.3, 0.2), wood)
    for i in range(6): sphere(0.12, (random.uniform(-0.4, 0.4), random.uniform(-0.3, 0.3), 0.9), M('#e87020'), 7, 5)
    return export('f_wheelbarrow')

def build_farm():
    for f in (f_barnwall, f_haystack, f_haybale, f_fence, f_tractor, f_tree, f_well, f_scarecrow, f_lamp, f_trough, f_corn, f_pumpkin, f_gascan, f_windmill, f_sails, f_silo, f_barn, f_birdhouse, f_wheelbarrow): f()
