"""Vaade silmadest: kangelaste käed ja relvad. python3 blender/props_vm.py [kalju|vilkur|sade|kild|vikat|kapi|all]
Iga mudel = models/opt/vm_<kangelane>.glb, osad R (parem käsi + relv), L (vasak käsi), vajadusel orb / arrow.
Telg: Blenderis +Y = ette (kaamera vaatesuund), +Z = üles, +X = paremale. Käe nullpunkt = ranne."""
import bpy, math, os, sys, random
from mathutils import Vector, Matrix, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from props import *
from props_kit import Rig, export_rig

def since(n): return PARTS[n:]
def xform(n, rot=(0, 0, 0), loc=(0, 0, 0), scale=1.0):
    T = Matrix.Translation(Vector(loc)) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Scale(scale, 4)
    for o in since(n):
        o.matrix_world = T @ o.matrix_world
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

# ------------------------------------------------------------------ käed
def arm(s, mat, r=0.045, r2=0.06, cuff=None, cuff_r=None):
    end = (s * 0.1, -0.21, -0.34)
    seg((0, 0.0, 0), end, r, mat, verts=12, r2=r2, name='sleeve')
    if cuff: cyl(cuff_r or r * 1.3, 0.04, (0, -0.012, -0.012), cuff, verts=12, rot=(math.radians(-58), 0, s * 0.15), name='cuff')

def fist(s, skin, glove=None, fat=1.0):
    g = glove or skin
    box((0.08 * fat, 0.085, 0.055 * fat), (0, 0.045, 0), g, bevel=0.016)
    for k in range(4):
        x = -0.03 + k * 0.02
        a, b, c = (x, 0.085, 0.012), (x, 0.112, -0.004), (x, 0.1, -0.03)
        seg(a, b, 0.0115 * fat, g, verts=7); seg(b, c, 0.0105 * fat, g, verts=7)
        sphere(0.0125 * fat, b, g, seg=8, rings=6)
    t = -s
    seg((t * 0.035, 0.03, 0.0), (t * 0.045, 0.07, 0.022), 0.013 * fat, g, verts=7)
    seg((t * 0.045, 0.07, 0.022), (t * 0.02, 0.098, 0.02), 0.012 * fat, g, verts=7)

def open_hand(s, skin):
    box((0.08, 0.08, 0.04), (0, 0.042, 0), skin, bevel=0.014)
    for k in range(4):
        x = -0.03 + k * 0.02; L = 0.045 + (0.008 if k in (1, 2) else 0)
        seg((x, 0.078, 0.004), (x, 0.078 + L, 0.012), 0.009, skin, verts=7)
        seg((x, 0.078 + L, 0.012), (x, 0.09 + L * 1.4, 0.03), 0.008, skin, verts=7)
    t = -s; seg((t * 0.035, 0.03, 0.0), (t * 0.065, 0.075, 0.02), 0.011, skin, verts=7)

def bone_hand(s, bone):
    box((0.07, 0.07, 0.03), (0, 0.04, 0), bone, bevel=0.01)
    for k in range(4):
        x = -0.026 + k * 0.0175
        a, b, c, d = (x, 0.075, 0.005), (x, 0.1, 0.0), (x, 0.112, -0.022), (x, 0.1, -0.04)
        for p, q in ((a, b), (b, c), (c, d)): seg(p, q, 0.006, bone, verts=6)
        for p in (a, b, c): sphere(0.0085, p, bone, seg=6, rings=4)
    t = -s; seg((t * 0.03, 0.025, 0), (t * 0.045, 0.07, 0.02), 0.007, bone, verts=6); sphere(0.009, (t * 0.045, 0.07, 0.02), bone, seg=6, rings=4)

def paw(s, fur, claw):
    sphere(0.075, (0, 0.045, 0.005), fur, seg=14, rings=10, scale=(1.15, 1.1, 0.7), smooth=True)
    for k in range(4):
        x = -0.045 + k * 0.03
        sphere(0.025, (x, 0.105, 0.012), fur, seg=8, rings=6, scale=(1, 1.2, 0.8), smooth=True)
        cone(0.01, 0.034, (x, 0.135, 0.008), claw, verts=6, rot=(math.radians(-95), 0, 0))

def rock_fist(s, rock, gem):
    ico(0.065, (0, 0.045, 0), rock, sub=1, scale=(1.15, 1.25, 0.9), amp=0.012, freq=18, seed=3 + s)
    for k in range(4):
        ico(0.02, (-0.036 + k * 0.024, 0.105, -0.01), rock, sub=1, amp=0.004, freq=30, seed=k)
    for k, (x, y, z, rx, rz) in enumerate([(0.0, 0.03, 0.05, 0.3, 0.0), (-0.035, 0.0, 0.045, 0.1, 0.5), (0.03, 0.06, 0.04, 0.6, -0.5), (0.012, -0.04, 0.05, -0.2, 0.2)]):
        cone(0.016 - k * 0.002, 0.07 - k * 0.008, (x, y, z + 0.02), gem, verts=5, rot=(rx, 0, rz))

# ------------------------------------------------------------------ relvad (pide +Z suunas, haarde kese nullis)
def w_axe():
    WOOD = M('#7a4a24', 0.8); WRAP = M('#3c2414', 0.9); STEEL = M('#a7afba', 0.35, 0.7); EDGE = M('#e4e9ef', 0.25, 0.8); GOLD = M('#c99a3a', 0.4, 0.6)
    cyl(0.017, 0.68, (0, 0, 0.2), WOOD, verts=10, r2=0.02, smooth=True)
    cyl(0.021, 0.12, (0, 0, 0), WRAP, verts=10)
    for z in (-0.05, 0.0, 0.05): torus(0.021, 0.004, (0, 0, z), WRAP, seg=10, rseg=4)
    sphere(0.026, (0, 0, -0.15), GOLD, seg=10, rings=6)
    box((0.06, 0.05, 0.12), (0, 0, 0.47), STEEL, bevel=0.01)
    for sd, big in ((-1, 1.0), (1, 0.75)):
        pts = [(0.025, -0.055), (0.09, -0.11), (0.15, -0.115), (0.19, -0.05), (0.2, 0.0), (0.19, 0.05), (0.15, 0.115), (0.09, 0.11), (0.025, 0.055)]
        pts = [(sd * x * big, z * big) for (x, z) in pts]
        if sd > 0: pts = pts[::-1]
        o = poly(pts, 0.022, (0, 0, 0), STEEL, rot=(math.radians(90), 0, 0), bevel=0.006); o.location = (0, 0.011, 0.47)
        bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.transform_apply(location=True)
        e = [(sd * 0.19 * big, -0.06 * big), (sd * 0.205 * big, 0.0), (sd * 0.19 * big, 0.06 * big)]
        for a, b in zip(e, e[1:]): seg((a[0], 0, 0.47 + a[1]), (b[0], 0, 0.47 + b[1]), 0.007, EDGE, verts=5)
    cone(0.025, 0.06, (0, 0, 0.56), STEEL, verts=6)

def w_crossbow():
    WOOD = M('#6a4224', 0.8); DARK = M('#3a2614', 0.85); STEEL = M('#9aa2ad', 0.35, 0.7); STR = M('#f0ead8', 0.9)
    box((0.04, 0.4, 0.045), (0, 0.13, 0.035), WOOD, bevel=0.01)
    box((0.036, 0.1, 0.07), (0, -0.07, 0.0), WOOD, bevel=0.012)
    box((0.02, 0.05, 0.02), (0, 0.03, -0.015), DARK, bevel=0.004)
    box((0.05, 0.03, 0.05), (0, 0.32, 0.04), STEEL, bevel=0.006)
    N = 8
    for sd in (-1, 1):
        prev = None
        for k in range(N + 1):
            t = k / N; x = sd * 0.2 * t; y = 0.33 - 0.07 * t * t; p = (x, y, 0.045)
            if prev: seg(prev, p, 0.012 - 0.005 * t, DARK, verts=6)
            prev = p
        tip = (sd * 0.2, 0.26, 0.045); seg(tip, (0, 0.12, 0.06), 0.0025, STR, verts=4)
        sphere(0.008, tip, STEEL, seg=6, rings=4)

def bolt():
    SHAFT = M('#c8a46a', 0.8); TIP = M('#c8ced6', 0.3, 0.8); FLET = M('#22c3e6', 0.7, emissive='#22c3e6', strength=0.6)
    seg((0, 0.12, 0.064), (0, 0.41, 0.064), 0.005, SHAFT, verts=6)
    cone(0.012, 0.035, (0, 0.425, 0.064), TIP, verts=6, rot=(math.radians(-90), 0, 0))
    for k in range(3):
        a = k * 2 * math.pi / 3
        box((0.002, 0.04, 0.016), (math.sin(a) * 0.008, 0.14, 0.064 + math.cos(a) * 0.008), FLET, rot=(0, a, 0))

def w_staff():
    WOOD = M('#5a3a1e', 0.8); GOLD = M('#e0b64a', 0.35, 0.7); GEM = M('#5cff7a', 0.3, emissive='#3aff6a', strength=3.0)
    lathe([(0.02, -0.16), (0.018, 0.0), (0.016, 0.3), (0.02, 0.42), (0.024, 0.46)], 10, (0, 0, 0), WOOD, smooth=True)
    torus(0.024, 0.006, (0, 0, 0.46), GOLD, seg=12, rseg=4)
    for k in range(4):
        a = k * math.pi / 2
        seg((math.cos(a) * 0.02, math.sin(a) * 0.02, 0.46), (math.cos(a) * 0.04, math.sin(a) * 0.04, 0.53), 0.005, GOLD, verts=5)
        seg((math.cos(a) * 0.04, math.sin(a) * 0.04, 0.53), (math.cos(a) * 0.022, math.sin(a) * 0.022, 0.58), 0.004, GOLD, verts=5)
    ico(0.035, (0, 0, 0.535), GEM, sub=1, scale=(1, 1, 1.3))
    sphere(0.016, (0, 0, -0.17), GOLD, seg=8, rings=6)

def w_scythe():
    WOOD = M('#3a2a20', 0.85); WRAP = M('#6a1a1a', 0.9); STEEL = M('#c9d0e0', 0.25, 0.8); DARK = M('#5a5f6a', 0.4, 0.6)
    cyl(0.017, 0.95, (0, 0, 0.2), WOOD, verts=10, smooth=True)
    cyl(0.02, 0.1, (0, 0, 0.0), WRAP, verts=10)
    seg((0, 0, 0.2), (0.0, 0.08, 0.21), 0.012, WOOD, verts=8)
    box((0.045, 0.06, 0.05), (0, 0, 0.66), DARK, bevel=0.008)
    pts = []
    for k in range(13):
        t = k / 12; a = t * 1.15
        pts.append((-(0.42 * math.sin(a)), 0.66 + 0.18 * (1 - math.cos(a)) * 0.5 - 0.05 * t * t))
    inner = []
    for k in range(13):
        t = k / 12; a = t * 1.05
        inner.append((-(0.36 * math.sin(a)), 0.66 - 0.11 * (1 - t) ** 1.5 + 0.02 * t))
    inner[-1] = pts[-1]
    outline = [(x, z) for (x, z) in pts] + [(x, z) for (x, z) in reversed(inner[1:-1])]
    o = poly(outline, 0.012, (0, 0, 0), STEEL, rot=(math.radians(90), 0, 0)); o.location = (0, 0.006, 0)
    bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.transform_apply(location=True)

# ------------------------------------------------------------------ kangelased
def hero(key):
    reset(); rig = Rig(); parents = {}
    if key == 'kalju':
        SK = M('#e0a878', 0.7); LEA = M('#6b4226', 0.85); FUR = M('#8a6a4a', 1.0); STUD = M('#b8bec8', 0.3, 0.8)
        for s, nm in ((1, 'R'), (-1, 'L')):
            arm(s, SK, r=0.04, r2=0.055)
            seg((s * 0.02, -0.04, -0.065), (s * 0.06, -0.13, -0.22), 0.052, LEA, verts=12, r2=0.06)
            for k in range(3): sphere(0.007, (s * 0.04 + 0.018 * (k - 1), -0.085, -0.115), STUD, seg=6, rings=4)
            ico(0.05, (s * 0.07, -0.15, -0.24), FUR, sub=1, scale=(1.3, 1.0, 0.8), amp=0.01, freq=20, seed=s)
            fist(s, SK, fat=1.08)
            if s > 0:
                n = len(PARTS); w_axe(); xform(n, rot=(math.radians(-22), math.radians(-10), math.radians(12)), loc=(0, 0.065, -0.008), scale=0.85)
            rig.group(nm)
    elif key == 'vilkur':
        GR = M('#2f9a55', 0.85); GRD = M('#1f6a3a', 0.9); GL = M('#5a3a22', 0.8)
        for s, nm in ((1, 'R'), (-1, 'L')):
            arm(s, GR, r=0.046, r2=0.062, cuff=GRD, cuff_r=0.058)
            fist(s, GL)
            if s > 0:
                n = len(PARTS); w_crossbow(); xform(n, rot=(math.radians(4), 0, math.radians(3)), loc=(0, 0.065, -0.01))
                rig.group(nm)
                n = len(PARTS); bolt(); xform(n, rot=(math.radians(4), 0, math.radians(3)), loc=(0, 0.065, -0.01)); rig.group('arrow'); parents['arrow'] = 'R'
            else: rig.group(nm)
    elif key == 'sade':
        PU = M('#5b4a9a', 0.85); PK = M('#e85a8a', 0.8); WH = M('#f4eef0', 0.8); SK = M('#f2c8a8', 0.7)
        FIRE = M('#ff8a2a', 0.5, emissive='#ff6a10', strength=4.0); FIRE2 = M('#ffd060', 0.5, emissive='#ffb030', strength=5.0)
        for s, nm in ((1, 'R'), (-1, 'L')):
            arm(s, PU, r=0.05, r2=0.075)
            for k in range(3): cyl(0.064 - k * 0.001, 0.016, (s * (0.006 + k * 0.006), -0.025 - k * 0.016, -0.03 - k * 0.026), PK if k % 2 == 0 else WH, verts=12, rot=(math.radians(-58), 0, s * 0.15))
            if s > 0:
                fist(s, SK)
                n = len(PARTS); w_staff(); xform(n, rot=(math.radians(-14), math.radians(-6), math.radians(10)), loc=(0, 0.065, -0.008))
            else:
                open_hand(s, SK)
                ico(0.028, (0.0, 0.07, 0.07), FIRE, sub=2, amp=0.006, freq=40); ico(0.016, (0.0, 0.07, 0.075), FIRE2, sub=1)
            rig.group(nm)
    elif key == 'kild':
        RK = M('#221a26', 0.95); RK2 = M('#3a2a40', 0.9); GEM = M('#ff5fc8', 0.3, emissive='#ff3fb8', strength=2.0)
        ORB = M('#ff8ae0', 0.2, emissive='#ff4fd0', strength=4.0)
        for s, nm in ((1, 'R'), (-1, 'L')):
            seg((0, 0, 0), (s * 0.1, -0.21, -0.34), 0.05, RK2, verts=8, r2=0.065)
            for k in range(3): ico(0.03, (s * (0.03 + k * 0.03), -0.06 - k * 0.06, -0.1 - k * 0.1), RK, sub=1, amp=0.008, freq=25, seed=k + s)
            cone(0.012, 0.05, (s * 0.05, -0.08, -0.08), GEM, verts=5, rot=(0.4, 0, -s * 0.5))
            rock_fist(s, RK, GEM)
            if s > 0:
                ico(0.04, (0, 0.08, 0.12), ORB, sub=0, scale=(1, 1, 1.4))
                for k in range(3):
                    a = k * 2.1; cone(0.008, 0.03, (math.cos(a) * 0.065, 0.08 + math.sin(a) * 0.065, 0.12), GEM, verts=4, rot=(0, 0, a))
            rig.group(nm)
    elif key == 'vikat':
        RB = M('#1c1c22', 0.95); RB2 = M('#2a2a34', 0.95); BN = M('#efe6d0', 0.6)
        for s, nm in ((1, 'R'), (-1, 'L')):
            seg((0, -0.02, 0), (s * 0.08, -0.2, -0.33), 0.022, BN, verts=6)
            lathe([(0.055, 0.0), (0.068, 0.05), (0.08, 0.16), (0.088, 0.3)], 12, (0, 0, 0), RB, smooth=False)
            n = len(PARTS) - 1; o = PARTS[n]
            bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
            o.matrix_world = Matrix.Translation((s * 0.005, -0.04, -0.02)) @ Euler((math.radians(122), 0, s * 0.28)).to_matrix().to_4x4(); bpy.ops.object.transform_apply(location=True, rotation=True)
            torus(0.062, 0.006, (s * 0.002, -0.035, -0.02), RB2, rot=(math.radians(32), 0, s * 0.28), seg=14, rseg=4)
            bone_hand(s, BN)
            if s > 0:
                n = len(PARTS); w_scythe(); xform(n, rot=(math.radians(-10), math.radians(25), math.radians(14)), loc=(0, 0.065, -0.012), scale=0.9)
            rig.group(nm)
    elif key == 'kapi':
        FUR = M('#d9772e', 0.95); FUR2 = M('#b85e20', 0.95); CL = M('#3a2418', 0.6)
        WAT = M('#4ac0ff', 0.1, emissive='#2aa0ff', strength=1.5); WAT2 = M('#c8f0ff', 0.1, emissive='#9ae0ff', strength=2.5)
        for s, nm in ((1, 'R'), (-1, 'L')):
            seg((0, -0.01, 0), (s * 0.1, -0.21, -0.34), 0.05, FUR, verts=12, r2=0.066)
            for k in range(4): ico(0.022, (s * (0.02 + k * 0.022), -0.05 - k * 0.045, -0.08 - k * 0.07), FUR2, sub=1, amp=0.006, freq=30, seed=k)
            paw(s, FUR, CL)
            rig.group(nm)
        ico(0.07, (0, 0, 0), WAT, sub=3, smooth=True)
        for k in range(5):
            a = k * 1.3; sphere(0.012, (math.cos(a) * 0.035, math.sin(a) * 0.035, (k - 2) * 0.015), WAT2, seg=8, rings=6, smooth=True)
        rig.group('orb')
    return export_rig('vm_' + key, rig, nose='-Y', parents=parents)

if __name__ == '__main__':
    arg = sys.argv[-1] if len(sys.argv) > 1 else 'all'
    for k in (['kalju', 'vilkur', 'sade', 'kild', 'vikat', 'kapi'] if arg == 'all' else [arg]): hero(k)
