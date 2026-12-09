"""Naljaesemed: python3 blender/props_fun.py [kummikana|pirukas|telefon|all] → models/opt/i_<nimi>.glb
Blenderis +Z = üles, +Y = ette."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from props import *

def i_kummikana():
    reset()
    Y = M('#ffe25a', 0.45); Y2 = M('#f5cf3a', 0.5); OR = M('#ff8a1a', 0.5); RED = M('#e8322a', 0.5); BK = M('#151515', 0.3); WH = M('#ffffff', 0.4); PK = M('#ff7a8a', 0.6)
    for s in (-1, 1):
        seg((s * 0.035, 0, 0), (s * 0.04, 0.0, 0.16), 0.012, OR, verts=7)
        for a in (-0.5, 0.0, 0.5): seg((s * 0.035, 0, 0), (s * 0.035 + math.sin(a) * 0.05, math.cos(a) * 0.05, -0.008), 0.008, OR, verts=5)
    sphere(0.14, (0, 0, 0.27), Y, seg=18, rings=12, scale=(0.85, 1.25, 0.95), smooth=True)
    for s in (-1, 1): sphere(0.07, (s * 0.115, -0.01, 0.29), Y2, seg=12, rings=8, scale=(0.35, 1.0, 0.75), rot=(0.3, 0, s * 0.2), smooth=True)
    for k in range(3): cone(0.03, 0.09, (0.0 + (k - 1) * 0.03, -0.19, 0.33 + k * 0.01), Y2, verts=6, rot=(math.radians(120), 0, (k - 1) * 0.3))
    pts = [(0, 0.12, 0.34), (0, 0.16, 0.44), (0, 0.15, 0.54), (0, 0.17, 0.62)]
    for a, b in zip(pts, pts[1:]): seg(a, b, 0.038, Y, verts=10)
    for p in pts[1:-1]: sphere(0.038, p, Y, seg=10, rings=6, smooth=True)
    sphere(0.068, (0, 0.19, 0.66), Y, seg=16, rings=10, scale=(0.9, 1.15, 1.0), smooth=True)
    cone(0.03, 0.08, (0, 0.27, 0.665), OR, verts=8, rot=(math.radians(-90), 0, 0))
    cone(0.024, 0.06, (0, 0.26, 0.64), OR, verts=8, rot=(math.radians(-115), 0, 0))
    sphere(0.02, (0, 0.25, 0.65), PK, seg=8, rings=6)
    for k in range(3): sphere(0.026 - k * 0.003, (0, 0.17 + k * 0.035, 0.73 - k * 0.012), RED, seg=10, rings=6, smooth=True)
    sphere(0.018, (0, 0.25, 0.61), RED, seg=8, rings=6, scale=(0.8, 1, 1.4))
    for s in (-1, 1):
        sphere(0.02, (s * 0.048, 0.22, 0.685), WH, seg=10, rings=6)
        sphere(0.011, (s * 0.06, 0.232, 0.688), BK, seg=8, rings=6)
    return export('i_kummikana')

def i_pirukas():
    reset()
    TIN = M('#c8cdd4', 0.35, 0.6); CR = M('#d99a4a', 0.8); CR2 = M('#b8762e', 0.85); CREAM = M('#fffaf0', 0.5); CH = M('#d81a2a', 0.3); ST = M('#3a7a2a', 0.7)
    lathe([(0.0, 0.0), (0.15, 0.0), (0.19, 0.06), (0.19, 0.065), (0.0, 0.065)], 24, (0, 0, 0), TIN, smooth=True)
    torus(0.185, 0.028, (0, 0, 0.07), CR, seg=24, rseg=8)
    for k in range(16):
        a = k * 2 * math.pi / 16; sphere(0.02, (math.cos(a) * 0.19, math.sin(a) * 0.19, 0.085), CR2, seg=6, rings=4)
    cyl(0.17, 0.02, (0, 0, 0.075), CR2, verts=24)
    ico(0.15, (0, 0, 0.1), CREAM, sub=3, scale=(1, 1, 0.45), amp=0.012, freq=6, smooth=True)
    for k in range(7):
        a = k * 2 * math.pi / 7; ico(0.045, (math.cos(a) * 0.11, math.sin(a) * 0.11, 0.15), CREAM, sub=2, smooth=True, scale=(1, 1, 0.9))
        cone(0.02, 0.04, (math.cos(a) * 0.11, math.sin(a) * 0.11, 0.19), CREAM, verts=6)
    ico(0.07, (0, 0, 0.17), CREAM, sub=2, smooth=True, scale=(1, 1, 0.8))
    sphere(0.034, (0, 0, 0.235), CH, seg=12, rings=8, smooth=True)
    seg((0, 0, 0.26), (0.02, 0.01, 0.31), 0.004, ST, verts=5)
    return export('i_pirukas')

def i_telefon():
    reset()
    BODY = M('#ff4fa3', 0.4); SCR = M('#9fe0ff', 0.2, emissive='#7fd0ff', strength=1.5); BK = M('#111111', 0.3); GL = M('#cfd8e0', 0.2, 0.7)
    box((0.085, 0.016, 0.165), (0, 0, 0), BODY, bevel=0.008)
    box((0.074, 0.004, 0.145), (0, -0.0085, 0), SCR, bevel=0.002)
    cyl(0.009, 0.006, (-0.022, 0.009, 0.06), BK, verts=10, rot=(math.radians(90), 0, 0))
    cyl(0.009, 0.006, (-0.022, 0.009, 0.036), BK, verts=10, rot=(math.radians(90), 0, 0))
    cyl(0.004, 0.004, (0.0, 0.0105, 0.066), GL, verts=8, rot=(math.radians(90), 0, 0))
    return export('i_telefon')

if __name__ == '__main__':
    arg = sys.argv[-1] if len(sys.argv) > 1 else 'all'
    fns = {'kummikana': i_kummikana, 'pirukas': i_pirukas, 'telefon': i_telefon}
    for k, f in fns.items():
        if arg in ('all', k): f()
