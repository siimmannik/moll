"""Kosmosejaama esemed (s_*). python3 blender/props.py kosmos"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from props import *

MET = '#5a6270'; MET_D = '#2b3140'; MET_L = '#9aa3b0'; CYAN = '#40e0ff'; ORANGE = '#ff8020'; RED = '#ff3030'; PURPLE = '#a040ff'
def GL(c='#40e0ff', s=1.2): return M(c, rough=0.3, emissive=c, strength=s)
def s_wall():
    """Jaama vahesein 4×4×0.5: paneelid, needid, valgusriba, torud, ventiil, ekraan."""
    reset(); random.seed(3)
    met = M(MET, rough=0.5, metallic=0.4); md = M(MET_D, rough=0.55, metallic=0.4); ml = M(MET_L, rough=0.45, metallic=0.5)
    box((4.0, 0.5, 4.0), (0, 0, 2.0), met)
    for (px, pz, w, h) in [(-1.2, 1.0, 1.4, 1.6), (1.2, 1.0, 1.4, 1.6), (0, 3.0, 3.6, 1.2)]:
        box((w, 0.08, h), (px, -0.27, pz), md, bevel=0.03)
        for dx in (-w / 2 + 0.12, w / 2 - 0.12):
            for dz in (-h / 2 + 0.12, h / 2 - 0.12): sphere(0.04, (px + dx, -0.32, pz + dz), ml, 6, 4)
    box((3.8, 0.1, 0.14), (0, -0.28, 2.0), GL(CYAN, 1.3))
    box((0.16, 0.14, 4.0), (-1.9, -0.3, 2.0), ml); box((0.16, 0.14, 4.0), (1.9, -0.3, 2.0), ml); box((4.2, 0.6, 0.2), (0, 0, 4.1), md); box((4.2, 0.6, 0.16), (0, 0, 0.08), md)
    cyl(0.08, 3.6, (-1.5, -0.35, 2.0), ml, verts=6); for_z = [0.6, 2.0, 3.4]
    for z in for_z: box((0.24, 0.16, 0.16), (-1.5, -0.3, z), md)
    box((1.2, 0.06, 0.7), (0, -0.32, 3.0), GL('#0a1a2a', 0.2))
    for k in range(4): box((0.3 + random.random() * 0.6, 0.02, 0.06), (-0.4 + random.random() * 0.3, -0.36, 2.78 + k * 0.14), GL(random.choice([CYAN, '#80ffb0', RED]), 1.0))
    for k in range(5): box((0.9, 0.04, 0.06), (1.2, -0.33, 0.6 + k * 0.16), M('#101418'))
    for k in range(3): sphere(0.06, (0.6 + k * 0.3, -0.34, 1.5), GL(random.choice([RED, '#40ff60', '#ffd020']), 1.4), 6, 4)
    box((1.0, 0.04, 0.3), (1.2, -0.31, 1.9), M('#e8c020')); box((1.0, 0.045, 0.3), (1.2, -0.315, 1.9), M('#1a1a1a'))  # hoiatusriba (topelt; lihtsuse mõttes must plaat kollasel)
    for k in range(4): box((0.12, 0.05, 0.32), (0.85 + k * 0.25, -0.32, 1.9), M('#e8c020'), rot=(0, 0.5, 0))
    return export('s_wall')

def s_pillar():
    reset(); met = M(MET, rough=0.5, metallic=0.4); md = M(MET_D)
    lathe([(0.9, 0), (0.75, 0.3), (0.7, 0.5), (0.62, 0.7), (0.62, 3.7), (0.72, 3.9), (0.85, 4.2), (0.85, 4.4)], 8, (0, 0, 0), met)
    for z in (1.2, 2.3, 3.4): torus(0.66, 0.06, (0, 0, z), md, seg=8, rseg=4)
    cyl(0.34, 3.0, (0, 0, 2.2), GL(CYAN, 1.4), verts=8)
    for k in range(4): a = k * 1.57; box((0.12, 0.7, 3.0), (math.cos(a) * 0.62, math.sin(a) * 0.62, 2.2), md, rot=(0, 0, a))
    for k in range(6): a = k * 1.047; box((0.2, 0.2, 0.3), (math.cos(a) * 0.9, math.sin(a) * 0.9, 0.15), md, rot=(0, 0, a))
    return export('s_pillar')

def s_crate():
    reset(); w = M('#dfe3e8', rough=0.5); o = M(ORANGE); md = M(MET_D, rough=0.5, metallic=0.4)
    box((1.6, 1.6, 1.6), (0, 0, 0.8), w, bevel=0.05)
    for (a, b) in ((-0.8, -0.8), (0.8, -0.8), (-0.8, 0.8), (0.8, 0.8)): box((0.2, 0.2, 1.7), (a, b, 0.8), md)
    for z in (0.15, 1.45): box((1.7, 1.7, 0.12), (0, 0, z), md)
    box((1.64, 0.3, 0.3), (0, 0, 0.8), o); box((0.3, 1.64, 0.3), (0, 0, 0.8), o)
    box((0.6, 0.04, 0.4), (0.4, -0.82, 1.1), GL(CYAN, 0.8)); box((0.3, 0.04, 0.12), (-0.45, -0.82, 1.15), M('#1a1a1a'))
    for k in range(3): box((0.02, 0.04, 0.2), (-0.55 + k * 0.1, -0.83, 1.15), w)
    return export('s_crate')

def s_cell():
    reset(); met = M(MET_L, rough=0.45, metallic=0.5); md = M(MET_D)
    lathe([(0.42, 0), (0.5, 0.1), (0.5, 1.4), (0.42, 1.5)], 10, (0, 0, 0), met)
    cyl(0.36, 1.05, (0, 0, 0.75), GL(CYAN, 1.5), verts=10)
    for k in range(4): a = k * 1.57; box((0.1, 0.16, 1.3), (math.cos(a) * 0.5, math.sin(a) * 0.5, 0.75), md, rot=(0, 0, a))
    cyl(0.55, 0.12, (0, 0, 1.5), md, verts=10); cyl(0.55, 0.12, (0, 0, 0.08), md, verts=10); cyl(0.14, 0.2, (0, 0, 1.65), md, verts=6)
    box((0.5, 0.05, 0.22), (0, -0.52, 0.45), M('#e8c020')); box((0.36, 0.06, 0.1), (0, -0.53, 0.45), M('#1a1a1a'))
    return export('s_cell')

def s_pod():
    reset(); md = M(MET_D, rough=0.5, metallic=0.4); ml = M(MET_L, rough=0.45, metallic=0.5); gl = M('#8fe0ff', rough=0.1)
    box((2.6, 1.1, 0.5), (0, 0, 0.25), md, bevel=0.04); box((2.7, 1.2, 0.1), (0, 0, 0.55), GL(CYAN, 0.7))
    lathe([(0.45, -1.1), (0.5, -0.9), (0.5, 0.9), (0.45, 1.1)], 10, (0, 0, 0), gl); b = bpy.context.object; b.rotation_euler = (0, math.pi / 2, 0); b.location = (0, 0, 0.95); bpy.ops.object.transform_apply(rotation=True)
    for x in (-1.15, 1.15): cyl(0.52, 0.12, (x, 0, 0.95), ml, verts=10, rot=(0, math.pi / 2, 0))
    box((1.6, 0.4, 0.3), (0, 0, 0.75), GL(CYAN, 0.9)); box((0.5, 0.3, 0.3), (0.4, 0, 0.9), M('#dfe8ff')); box((0.9, 0.34, 0.2), (-0.3, 0, 0.88), M('#dfe8ff'))
    for k in range(3): box((0.12, 0.12, 0.08), (0.8 - k * 0.25, 0.62, 0.55), GL(random.choice([RED, '#40ff60']), 1.2))
    return export('s_pod')

def s_antenna():
    reset(); ml = M(MET_L, rough=0.45, metallic=0.5); md = M(MET_D)
    box((0.9, 0.9, 0.5), (0, 0, 0.25), md, bevel=0.03); lathe([(0.25, 0.5), (0.18, 2), (0.12, 6)], 6, (0, 0, 0), ml)
    for z in (2.5, 3.9, 5.3):
        for k in range(3): a = k * 2.09 + z; box((1.6, 0.05, 0.05), (0, 0, z), ml, rot=(0, 0, a))
    lathe([(0.05, 0), (0.6, 0.15), (0.9, 0.4)], 10, (0.5, 0, 5.2), ml); b = bpy.context.object; b.rotation_euler = (0, 0.9, 0); bpy.ops.object.transform_apply(rotation=True)
    cyl(0.03, 0.7, (0.9, 0, 5.4), md, verts=4, rot=(0, 0.9, 0)); sphere(0.2, (0, 0, 6.2), GL(RED, 1.6), 6, 4)
    return export('s_antenna')

def s_asteroid():
    reset(); rock = M('#6a6a72'); rd = M('#4a4a52')
    ico(1.5, (0, 0, 1.0), rock, sub=2, scale=(1.25, 0.85, 1), amp=0.4, freq=1.4, seed=5)
    ico(0.7, (1.2, -0.7, 0.5), rd, sub=1, amp=0.25, freq=2, seed=6); ico(0.45, (-1.3, 0.8, 0.3), rd, sub=1, amp=0.2, freq=2, seed=7)
    for i in range(3): sphere(0.12, (random.uniform(-1, 1), random.uniform(-0.6, 0.6), 1.6 + random.uniform(-0.3, 0.3)), GL(PURPLE, 1.3), 6, 4)
    return export('s_asteroid')

def s_lamp():
    reset(); ml = M(MET_L, rough=0.45, metallic=0.5); md = M(MET_D)
    cyl(0.3, 0.15, (0, 0, 0.07), md, verts=8); lathe([(0.14, 0.15), (0.1, 3.0)], 6, (0, 0, 0), ml)
    cyl(0.28, 0.16, (0, 0, 3.1), md, verts=8); sphere(0.36, (0, 0, 3.4), GL('#9fe0ff', 1.3), 10, 7); torus(0.4, 0.04, (0, 0, 3.4), md, seg=10, rseg=4); cyl(0.04, 0.6, (0, 0, 3.95), ml, verts=4)
    return export('s_lamp')

def s_teleporter():
    reset(); md = M(MET_D, rough=0.5, metallic=0.4); ml = M(MET_L, rough=0.45, metallic=0.5)
    lathe([(1.5, 0), (1.45, 0.14), (1.2, 0.2)], 12, (0, 0, 0), md); cyl(1.0, 0.06, (0, 0, 0.23), GL(PURPLE, 1.3), verts=12)
    for k in range(4):
        a = k * 1.57 + 0.78; cyl(0.07, 1.8, (math.cos(a) * 1.3, math.sin(a) * 1.3, 0.9), ml, verts=6); sphere(0.12, (math.cos(a) * 1.3, math.sin(a) * 1.3, 1.85), GL(PURPLE, 1.4), 6, 4)
        box((0.2, 0.2, 0.3), (math.cos(a) * 1.3, math.sin(a) * 1.3, 0.3), md, rot=(0, 0, a))
    torus(1.3, 0.05, (0, 0, 1.85), ml, seg=16, rseg=4)
    return export('s_teleporter')

def s_plant():
    reset(); random.seed(9)
    stem = M('#6a3fa8'); soil = M('#3a2a4a'); md = M(MET_D)
    box((3.2, 3.2, 0.3), (0, 0, 0.15), md, bevel=0.03); box((2.9, 2.9, 0.1), (0, 0, 0.33), soil)
    for i in range(6):
        cx = random.uniform(-1.1, 1.1); cy = random.uniform(-1.1, 1.1); h = random.uniform(1.0, 1.7)
        seg((cx, cy, 0.3), (cx + random.uniform(-0.2, 0.2), cy + random.uniform(-0.2, 0.2), 0.3 + h), 0.07, stem, verts=5, r2=0.04)
        c = random.choice([PURPLE, '#ff40c0', '#7040ff']); sphere(random.uniform(0.3, 0.45), (cx, cy, 0.3 + h + 0.2), GL(c, 0.5), 8, 6)
        for k in range(3): a = random.uniform(0, 6.28); poly([(0, -0.06), (0.5, -0.15), (0.75, 0), (0.5, 0.15), (0, 0.06)], 0.02, (cx, cy, 0.3 + h * 0.5), M('#5a9a5a'), rot=(0, -0.4, a))
    for i in range(4): sphere(0.08, (random.uniform(-1.2, 1.2), random.uniform(-1.2, 1.2), random.uniform(1.5, 2.4)), GL('#80ffb0', 1.5), 5, 4)
    return export('s_plant')

def s_airlock():
    reset(); met = M(MET, rough=0.5, metallic=0.4); md = M(MET_D); ml = M(MET_L, rough=0.45, metallic=0.5)
    for x in (-1.7, 1.7): box((0.6, 0.8, 3.6), (x, 0, 1.8), met, bevel=0.03)
    box((4.0, 0.8, 0.6), (0, 0, 3.7), met, bevel=0.03)
    box((2.8, 0.4, 3.3), (0, 0, 1.65), md); box((0.1, 0.42, 3.0), (0, 0, 1.6), GL(RED, 1.0)); box((2.6, 0.42, 0.12), (0, 0, 3.2), GL(RED, 1.2))
    for z in (0.8, 1.6, 2.4): box((0.5, 0.44, 0.06), (-0.7, 0, z), ml); box((0.5, 0.44, 0.06), (0.7, 0, z), ml)
    box((1.0, 0.06, 0.35), (0, -0.44, 2.7), M('#e8c020')); box((0.3, 0.08, 0.3), (-1.7, -0.42, 2.2), GL('#40ff60', 1.2)); box((0.5, 0.08, 0.2), (1.7, -0.42, 2.2), GL('#0a1a2a', 0.3))
    for k in range(4): sphere(0.05, (-1.7 + 0.3 * (k % 2), -0.42 - 0.02, 3.4 - 0.2 * (k // 2)), GL(random.choice([RED, CYAN]), 1.2), 5, 4)
    return export('s_airlock')

def s_barrier():
    reset(); md = M(MET_D, rough=0.5, metallic=0.4); ml = M(MET_L, rough=0.45, metallic=0.5)
    box((3.8, 0.4, 0.3), (0, 0, 0.15), md); box((0.2, 0.3, 1.1), (-1.85, 0, 0.55), ml); box((0.2, 0.3, 1.1), (1.85, 0, 0.55), ml)
    box((3.5, 0.04, 0.75), (0, 0, 0.7), M(CYAN, rough=0.2, emissive=CYAN, strength=0.8))
    for x in (-1.85, 1.85): sphere(0.08, (x, 0, 1.15), GL(CYAN, 1.5), 5, 4)
    for k in range(6): box((0.5, 0.06, 0.06), (-1.5 + k * 0.6, -0.2, 0.32), M('#e8c020'))
    return export('s_barrier')

def s_console():
    reset(); md = M(MET_D, rough=0.5, metallic=0.4); ml = M(MET_L, rough=0.45, metallic=0.5)
    box((1.6, 0.8, 0.9), (0, 0, 0.45), md, bevel=0.03); b = box((1.5, 0.7, 0.12), (0, -0.1, 1.0), ml, rot=(0.5, 0, 0)); b.location = (0, -0.1, 1.0)
    s = box((1.3, 0.04, 0.5), (0, -0.3, 1.05), GL('#0a1a2a', 0.3), rot=(0.5, 0, 0)); s.location = (0, -0.28, 1.06)
    random.seed(4)
    for k in range(6): bb = box((0.4 + random.random() * 0.7, 0.02, 0.05), (-0.2 + random.random() * 0.2, -0.32, 0.9 + k * 0.06), GL(random.choice([CYAN, '#80ffb0', RED]), 1.0), rot=(0.5, 0, 0)); bb.location = (-0.2 + random.random() * 0.2, -0.33 + k * 0.03, 0.9 + k * 0.06)
    for k in range(5): sphere(0.05, (-0.5 + k * 0.25, -0.5, 0.78), GL(random.choice([RED, '#40ff60', '#ffd020']), 1.4), 5, 4)
    cyl(0.08, 0.6, (0.6, 0.2, 1.3), ml, verts=6); box((0.5, 0.05, 0.35), (0.6, 0.2, 1.7), GL(CYAN, 0.8))
    return export('s_console')

def s_dome():
    reset(); md = M(MET_D, rough=0.5, metallic=0.4); gl = M('#8fe0ff', rough=0.1)
    lathe([(4.5, 0), (4.5, 1.2), (4.2, 1.4)], 12, (0, 0, 0), md)
    sphere(4.0, (0, 0, 1.4), gl, 14, 8, scale=(1, 1, 0.75))
    for k in range(12): a = k * 0.5236; seg((math.cos(a) * 4.0, math.sin(a) * 4.0, 1.4), (0, 0, 4.4), 0.06, md, verts=4)
    torus(4.05, 0.08, (0, 0, 1.45), md, seg=14, rseg=4); cyl(0.1, 2, (0, 0, 5.2), md, verts=4); sphere(0.2, (0, 0, 6.2), GL(RED, 1.5), 6, 4)
    for k in range(4): a = k * 1.57; box((1.2, 0.8, 0.9), (math.cos(a) * 4.6, math.sin(a) * 4.6, 0.45), md, rot=(0, 0, a))
    return export('s_dome')

def s_solar():
    reset(); ml = M(MET_L, rough=0.45, metallic=0.5); md = M(MET_D); panel = M('#1a2a5a', rough=0.2, metallic=0.5)
    cyl(0.25, 4.5, (0, 0, 2.25), ml, verts=6); box((0.9, 0.9, 0.3), (0, 0, 0.15), md)
    p = box((5, 3, 0.15), (0, 0, 4.8), md, rot=(-0.6, 0, 0)); p.location = (0, -0.6, 4.8)
    for i in range(4):
        for j in range(2): q = box((1.1, 1.3, 0.04), (-1.85 + i * 1.25, -0.7 + j * 1.4, 4.9), panel, rot=(-0.6, 0, 0)); v = Vector((-1.85 + i * 1.25, -0.75 + j * 1.4, 0)); v.rotate(Matrix.Rotation(-0.6, 3, 'X')); q.location = (v.x, v.y - 0.6, 4.8 + v.z + 0.1)
    return export('s_solar')

def build_kosmos():
    for f in (s_wall, s_pillar, s_crate, s_cell, s_pod, s_antenna, s_asteroid, s_lamp, s_teleporter, s_plant, s_airlock, s_barrier, s_console, s_dome, s_solar): f()
