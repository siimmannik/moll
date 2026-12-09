"""Tüütud turistid (Raekoja plats) – detailsed Blenderi tegelased. Kehaosad on eraldi objektid (legL, legR, armL, armR, head),
et mäng saaks neid liigutada (userData.legs/arm). Nägu vaatab -Y (glTF +Z). Materjalide nimed skin/shirt/shorts/hair
võimaldavad mängus värve kloonipõhiselt vahetada. Käivita: python3 blender/props.py turist | tr_selfie"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
from props import *
import common as C

SKIN = '#f2c9a0'; SKIN_D = '#d9a070'; WHITE = '#f4f4f0'; BLK = '#15171c'

def empty(name, loc):
    e = bpy.data.objects.new(name, None); e.location = loc; bpy.context.collection.objects.link(e); return e

def parent(children, emp):
    for c in children:
        if c is None: continue
        c.parent = emp; c.matrix_parent_inverse = emp.matrix_world.inverted()

def NM(name, hexs, rough=0.85, metallic=0.0, emissive=None, strength=0.0):
    """Nimeline materjal (mängus kloonipõhiseks värvimiseks)."""
    m = C.material(name, C.rgb(hexs), rough=rough, metallic=metallic, emissive=C.rgb(emissive) if emissive else None, emit_strength=strength)
    return m

def pattern_image(kind, seed=1):
    """Väike mustritekstuur (havai-särk / triibud) PIL-iga → Blender image."""
    from PIL import Image, ImageDraw
    import os, tempfile
    random.seed(seed); S = 128; im = Image.new('RGB', (S, S), (255, 255, 255)); d = ImageDraw.Draw(im)
    if kind == 'hawaii':
        for k in range(26):
            x, y = random.randint(0, S), random.randint(0, S); r = random.randint(6, 11); col = random.choice([(255, 80, 60), (255, 200, 40), (60, 200, 120), (255, 255, 255), (40, 120, 220)])
            for a in range(5):
                ang = a / 5 * 6.283; d.ellipse((x + math.cos(ang) * r - r * .55, y + math.sin(ang) * r - r * .55, x + math.cos(ang) * r + r * .55, y + math.sin(ang) * r + r * .55), fill=col)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 230, 60))
            for l in range(2):
                lx, ly = random.randint(0, S), random.randint(0, S); d.polygon([(lx, ly), (lx + 14, ly - 6), (lx + 22, ly + 4), (lx + 8, ly + 8)], fill=(40, 150, 80))
    elif kind == 'stripes':
        for k in range(0, S, 16): d.rectangle((0, k, S, k + 8), fill=(40, 90, 200))
    elif kind == 'stickers':
        im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for k in range(9):
            x, y = random.randint(8, S - 30), random.randint(8, S - 30); col = random.choice([(255, 80, 60), (255, 200, 40), (60, 200, 120), (40, 120, 220), (255, 255, 255)])
            if k % 3 == 0: d.ellipse((x, y, x + 24, y + 24), fill=col + (255,))
            else: d.rectangle((x, y, x + 26, y + 16), fill=col + (255,))
            d.rectangle((x + 5, y + 6, x + 19, y + 9), fill=(20, 20, 20, 255))
    p = os.path.join(tempfile.gettempdir(), f'tex_{kind}_{seed}.png'); im.save(p)
    return C.load_image(p)

# ---------------------------------------------------------------- kehaosad
def make_leg(x, skin, shorts, shoe='sandal', sock=True, hairy=False, name='legL'):
    emp = empty(name, (x, 0, 0.78)); parts = []
    parts.append(cyl(0.15, 0.36, (x, 0, 0.6), shorts, verts=10, bevel=0.03))            # püksisäär
    parts.append(cyl(0.12, 0.32, (x, 0, 0.36), skin, verts=10, r2=0.1))                 # säär
    parts.append(sphere(0.115, (x, 0, 0.42), skin, 10, 6))                                # põlv
    if hairy:
        for k in range(8): parts.append(box((0.01, 0.01, 0.04), (x + random.uniform(-.1, .1), random.uniform(-.1, .1), random.uniform(.25, .5)), M('#3a2a1a')))
    if sock: parts.append(cyl(0.105, 0.1, (x, 0, 0.19), M(WHITE), verts=10))
    if shoe == 'sandal':
        parts.append(box((0.26, 0.42, 0.05), (x, -0.06, 0.03), M('#8a5a2b'), bevel=0.02))
        parts.append(box((0.24, 0.05, 0.05), (x, -0.16, 0.08), M('#5a3a1c'))); parts.append(box((0.24, 0.05, 0.05), (x, 0.02, 0.08), M('#5a3a1c')))
        for t in range(3): parts.append(sphere(0.03, (x - 0.06 + t * 0.06, -0.24, 0.07), skin, 6, 4))   # varbad
    elif shoe == 'sneaker':
        parts.append(box((0.26, 0.44, 0.14), (x, -0.06, 0.09), M(WHITE), bevel=0.04)); parts.append(box((0.27, 0.45, 0.04), (x, -0.06, 0.02), M('#d8d8d0'), bevel=0.01))
        parts.append(box((0.16, 0.2, 0.03), (x, -0.06, 0.165), M('#d04030')))
        for k in range(3): parts.append(box((0.14, 0.02, 0.015), (x, -0.14 + k * 0.06, 0.17), M(WHITE)))   # paelad
    elif shoe == 'boot':
        parts.append(box((0.27, 0.44, 0.2), (x, -0.06, 0.12), M('#6a4a2a'), bevel=0.04)); parts.append(box((0.28, 0.46, 0.05), (x, -0.06, 0.025), M('#2a2a2a'), bevel=0.01))
        parts.append(cyl(0.13, 0.12, (x, 0, 0.26), M('#6a4a2a'), verts=10)); parts.append(box((0.1, 0.02, 0.1), (x, -0.1, 0.22), M('#c8a060')))
    elif shoe == 'dress':
        parts.append(box((0.24, 0.42, 0.1), (x, -0.06, 0.07), M('#1a1a1a', rough=0.3), bevel=0.04)); parts.append(box((0.25, 0.43, 0.03), (x, -0.06, 0.015), M('#3a2a1a')))
    parent(parts, emp); return emp

def make_arm(x, skin, shirt, name='armR', rot=(0, 0, 0), sleeve=True):
    emp = empty(name, (x, 0, 1.45)); parts = []
    s = 1 if x > 0 else -1
    if sleeve: parts.append(cyl(0.12, 0.2, (x, 0, 1.36), shirt, verts=10, bevel=0.02))
    parts.append(cyl(0.09, 0.3, (x, 0, 1.15), skin, verts=10, r2=0.08))            # õlavars
    parts.append(sphere(0.085, (x, 0, 1.0), skin, 8, 6))                               # küünarnukk
    parts.append(cyl(0.075, 0.3, (x, 0, 0.85), skin, verts=10, r2=0.065))          # käsivars
    parts.append(sphere(0.1, (x, 0, 0.66), skin, 8, 6, scale=(1, 0.7, 1.1)))         # käsi
    for f in range(4): parts.append(cyl(0.022, 0.12, (x - 0.045 + f * 0.03, -0.02, 0.55), skin, verts=6))   # sõrmed
    parts.append(cyl(0.024, 0.09, (x + s * 0.08, -0.04, 0.64), skin, verts=6, rot=(0, s * 0.8, 0)))          # pöial
    parent(parts, emp); emp['pose'] = list(rot); return emp   # pööre pannakse peale alles ekspordis (pärast tarvikute külgepanekut)

def make_torso(skin, shirt, shorts, belly=0.0, collar=True, buttons=True, belt=True):
    parts = []
    prof = [(0.36, 0.72), (0.4, 0.8), (0.42 + belly, 1.0), (0.4 + belly * 0.6, 1.25), (0.38, 1.45), (0.3, 1.55), (0.12, 1.6)]
    parts.append(lathe(prof, 14, (0, 0, 0), shirt))
    parts.append(cyl(0.11, 0.16, (0, 0, 1.62), skin, verts=10))                       # kael
    if collar:
        parts.append(torus(0.17, 0.035, (0, -0.02, 1.57), shirt, seg=14, rseg=5))
        parts.append(box((0.06, 0.04, 0.14), (-0.1, -0.33, 1.5), shirt, rot=(0.2, 0, 0.3))); parts.append(box((0.06, 0.04, 0.14), (0.1, -0.33, 1.5), shirt, rot=(0.2, 0, -0.3)))
    if buttons:
        for k in range(4): parts.append(sphere(0.022, (0, -(0.41 + belly * (1 - abs(k - 1.5) / 2)), 0.9 + k * 0.18), M(WHITE), 6, 4))
        parts.append(box((0.02, 0.01, 0.7), (0, -(0.415 + belly * 0.7), 1.15), M('#000000')))  # särgi vahe
    parts.append(box((0.82, 0.72, 0.1), (0, 0, 0.75), shorts, bevel=0.03))            # pükste vöö
    if belt: parts.append(box((0.84, 0.74, 0.05), (0, 0, 0.78), M('#5a3a1c'), bevel=0.01)); parts.append(box((0.08, 0.02, 0.07), (0, -0.38, 0.78), M('#c8ccd4', metallic=0.6, rough=0.3)))
    return parts

def make_head(skin, hair_col, hair='short', glasses=None, beard=False, nose_white=False):
    emp = empty('head', (0, 0, 1.9)); parts = []
    parts.append(sphere(0.36, (0, 0, 1.9), skin, 16, 10, scale=(1, 0.95, 1.05)))
    for s in (-1, 1): parts.append(sphere(0.07, (s * 0.35, 0.02, 1.9), skin, 8, 5, scale=(0.5, 1, 1)))   # kõrvad
    parts.append(sphere(0.055, (0, -0.36, 1.86), M(WHITE) if nose_white else skin, 8, 5))                  # nina
    for s in (-1, 1):
        parts.append(sphere(0.06, (s * 0.13, -0.3, 1.95), M(WHITE), 8, 5)); parts.append(sphere(0.03, (s * 0.13, -0.35, 1.95), M('#1a1a1a'), 6, 4))
        parts.append(box((0.12, 0.02, 0.025), (s * 0.13, -0.32, 2.05), M(hair_col), rot=(0, s * 0.15, 0)))            # kulm
    parts.append(torus(0.06, 0.012, (0, -0.31, 1.76), M('#a04040'), seg=10, rseg=4, rot=(math.pi / 2, 0, 0)))          # suu
    hm = M(hair_col)
    if hair == 'short':
        h = sphere(0.375, (0, 0.03, 1.94), hm, 14, 8, scale=(1, 0.95, 0.85)); parts.append(h)
        for k in range(10): parts.append(box((0.06, 0.06, 0.08), (random.uniform(-.25, .25), random.uniform(-.1, .3), 2.24 + random.uniform(0, .04)), hm, rot=(random.uniform(-.4, .4), random.uniform(-.4, .4), 0)))
    elif hair == 'bald':
        for s in (-1, 1): parts.append(sphere(0.2, (s * 0.25, 0.08, 1.85), hm, 8, 5, scale=(0.5, 0.9, 0.9)))
    elif hair == 'pony':
        parts.append(sphere(0.375, (0, 0.03, 1.94), hm, 14, 8, scale=(1, 0.95, 0.85))); parts.append(cyl(0.07, 0.45, (0, 0.34, 1.75), hm, verts=8, rot=(0.5, 0, 0))); parts.append(torus(0.06, 0.02, (0, 0.3, 1.95), M('#d04080'), seg=8, rseg=4, rot=(1.1, 0, 0)))
    elif hair == 'grey':
        parts.append(sphere(0.375, (0, 0.03, 1.94), hm, 14, 8, scale=(1, 0.95, 0.8)))
    if beard:
        parts.append(sphere(0.3, (0, -0.1, 1.72), hm, 10, 6, scale=(1, 0.9, 0.55)))
        for k in range(12): parts.append(box((0.03, 0.03, 0.07), (random.uniform(-.2, .2), -0.28 + random.uniform(-.06, .06), 1.55 + random.uniform(0, .1)), hm, rot=(random.uniform(-.3, .3), 0, random.uniform(-.3, .3))))
    if glasses == 'sun':
        fr = M('#1a1a1a', rough=0.3)
        for s in (-1, 1): parts.append(box((0.19, 0.03, 0.13), (s * 0.14, -0.37, 1.95), M('#101418', rough=0.15, metallic=0.4), bevel=0.02)); parts.append(box((0.21, 0.02, 0.15), (s * 0.14, -0.365, 1.95), fr, bevel=0.02))
        parts.append(box((0.06, 0.02, 0.03), (0, -0.375, 1.95), fr)); [parts.append(box((0.02, 0.36, 0.02), (s * 0.33, -0.18, 1.96), fr)) for s in (-1, 1)]
    elif glasses == 'round':
        for s in (-1, 1): parts.append(torus(0.075, 0.012, (s * 0.13, -0.36, 1.95), M('#c8a040', metallic=0.6, rough=0.3), seg=12, rseg=4, rot=(math.pi / 2, 0, 0)))
        parts.append(box((0.06, 0.012, 0.012), (0, -0.36, 1.95), M('#c8a040', metallic=0.6)))
    parent(parts, emp); return emp, parts

def rig(legL, legR, armL, armR, head):
    """Objektid on juba õigete nimedega; midagi lisaks pole vaja – eksport säilitab hierarhia."""
    pass

def export_char(key):
    for o in bpy.data.objects:
        if o.get('pose') is not None: o.rotation_euler = tuple(o['pose'])
    bpy.ops.object.select_all(action='SELECT')
    import os
    path = os.path.join(OUT, key + '.glb')
    kw = dict(filepath=path, export_format='GLB', export_animations=False, export_apply=True, export_yup=True, export_skins=False, export_morph=False, export_image_format='AUTO')
    try: bpy.ops.export_scene.gltf(**kw)
    except TypeError:
        kw.pop('export_image_format', None); bpy.ops.export_scene.gltf(**kw)
    tris = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == 'MESH' for p in o.data.polygons)
    print(f'GLB {key}: {round(os.path.getsize(path)/1024)} kB, {tris} tri')

# ---------------------------------------------------------------- tegelased
def tr_selfie():
    """Selfie-turist: havai-särk, nokamüts, päikeseprillid, selfiepulk, vöökott, plätud."""
    reset(); random.seed(1)
    skin = NM('skin', SKIN); shirt = C.material('shirt', (1, 1, 1), rough=0.9, image=pattern_image('hawaii', 1)); shorts = NM('shorts', '#d8d0b8'); hair = '#3a2a1a'
    make_torso(skin, shirt, shorts, belly=0.06)
    box((0.3, 0.14, 0.2), (0.28, -0.3, 0.86), M('#d04030'), bevel=0.03); box((0.26, 0.02, 0.02), (0.28, -0.38, 0.9), M('#2a2a2a'))   # vöökott
    torus(0.42, 0.015, (0, 0, 0.8), M('#2a2a2a'), seg=16, rseg=4)
    legL = make_leg(-0.17, skin, shorts, 'sandal', sock=False, hairy=True, name='legL'); legR = make_leg(0.17, skin, shorts, 'sandal', sock=False, hairy=True, name='legR')
    head, hp = make_head(skin, hair, 'short', glasses='sun')
    cap = M('#d83030'); hp2 = [cyl(0.39, 0.16, (0, 0.02, 2.2), cap, verts=14), cyl(0.34, 0.1, (0, 0.02, 2.31), cap, verts=14), box((0.34, 0.3, 0.03), (0, -0.4, 2.14), cap, bevel=0.01), sphere(0.03, (0, 0.02, 2.37), cap, 6, 4)]
    for k in range(4): hp2.append(box((0.01, 0.4, 0.15), (0, 0.02, 2.24), M('#a82020'), rot=(0, 0, k * 0.78)))   # mütsi õmblused
    parent(hp2, head)
    armL = make_arm(-0.45, skin, shirt, 'armL', rot=(0.2, 0, 0.15))
    armR = make_arm(0.45, skin, shirt, 'armR', rot=(-1.9, 0, -0.2))
    # selfiepulk + telefon (parema käe küljes)
    st = [cyl(0.02, 0.9, (0.45, 0, 0.15), M('#2a2a2a', rough=0.4, metallic=0.5), verts=8), cyl(0.028, 0.16, (0.45, 0, 0.62), M('#1a1a1a'), verts=8), cyl(0.024, 0.3, (0.45, 0, -0.3), M('#8a8f9c', rough=0.3, metallic=0.7), verts=8),
          box((0.06, 0.06, 0.05), (0.45, 0, -0.48), M('#1a1a1a')), box((0.32, 0.03, 0.62), (0.45, 0, -0.75), M('#1a1a1a', rough=0.3), bevel=0.01), box((0.28, 0.005, 0.56), (0.45, -0.018, -0.75), M('#9fe0ff', emissive='#9fe0ff', strength=0.6)), box((0.06, 0.008, 0.06), (0.35, 0.018, -0.5), M('#333333'))]
    parent(st, armR)
    export_char('tr_selfie')

def tr_kaamera():
    """Kaameraturist: ämbrimüts, vest taskutega, suur kaamera rihmaga, khaki-püksid, sokid+sandaalid, päikesekreem ninal."""
    reset(); random.seed(2)
    skin = NM('skin', '#e8b48a'); shirt = NM('shirt', '#e8e0c8'); shorts = NM('shorts', '#b8a878'); hair = '#6a4a2a'
    make_torso(skin, shirt, shorts, belly=0.03, buttons=False)
    vest = M('#7a7a5a')
    lathe([(0.39, 0.82), (0.44, 1.0), (0.43, 1.25), (0.41, 1.45), (0.33, 1.52)], 14, (0, 0, 0), vest)
    box((0.03, 0.01, 0.6), (0, -0.44, 1.15), M('#2a2a2a'))   # lukk
    for (x, z, w, h) in [(-0.2, 1.3, 0.2, 0.14), (0.2, 1.3, 0.2, 0.14), (-0.22, 1.0, 0.24, 0.18), (0.22, 1.0, 0.24, 0.18)]:
        box((w, 0.04, h), (x, -0.44, z), M('#6a6a4a'), bevel=0.01); box((w, 0.05, 0.03), (x, -0.445, z + h / 2), M('#5a5a40')); sphere(0.015, (x, -0.47, z + h / 2 - 0.02), M('#c8ccd4', metallic=0.6), 6, 4)
    # kaamera rihmaga
    for s in (-1, 1): box((0.05, 0.02, 0.7), (s * 0.28, -0.44, 1.2), M('#2a2a2a'), rot=(0, s * 0.2, 0))
    cam = box((0.46, 0.22, 0.3), (0, -0.55, 0.92), M('#1a1a1a', rough=0.5), bevel=0.03)
    box((0.2, 0.08, 0.1), (0, -0.5, 1.1), M('#1a1a1a'), bevel=0.02); box((0.14, 0.06, 0.06), (0.16, -0.5, 1.09), M('#2a2a2a'))
    cyl(0.1, 0.22, (0, -0.76, 0.92), M('#2a2a2a'), verts=12, rot=(math.pi / 2, 0, 0)); cyl(0.12, 0.06, (0, -0.86, 0.92), M('#1a1a1a'), verts=12, rot=(math.pi / 2, 0, 0)); cyl(0.07, 0.02, (0, -0.9, 0.92), M('#3060a0', rough=0.1, metallic=0.5), verts=12, rot=(math.pi / 2, 0, 0))
    torus(0.1, 0.012, (0, -0.8, 0.92), M('#c8c8c0'), seg=12, rseg=4, rot=(math.pi / 2, 0, 0))
    box((0.14, 0.08, 0.06), (-0.14, -0.6, 1.08), M('#9fe0ff', emissive='#9fe0ff', strength=1.2))   # välk
    legL = make_leg(-0.17, skin, shorts, 'sandal', sock=True, name='legL'); legR = make_leg(0.17, skin, shorts, 'sandal', sock=True, name='legR')
    head, hp = make_head(skin, hair, 'short', glasses='round', nose_white=True)
    hat = M('#d8c8a0'); hp2 = [cyl(0.33, 0.26, (0, 0, 2.22), hat, verts=14, r2=0.3), cyl(0.56, 0.03, (0, 0, 2.1), hat, verts=16, r2=0.36), torus(0.31, 0.02, (0, 0, 2.14), M('#8a6a3a'), seg=14, rseg=4)]
    parent(hp2, head)
    armL = make_arm(-0.45, skin, shirt, 'armL', rot=(-1.1, 0, 0.5)); armR = make_arm(0.45, skin, shirt, 'armR', rot=(-1.3, 0, -0.5))
    export_char('tr_kaamera')

def tr_seljakott():
    """Seljakotiturist: hiidkott rulli, pudeli ja kruusiga, matkamüts, habe, matkakepid, saapad, sokid."""
    reset(); random.seed(3)
    skin = NM('skin', '#d9a070'); shirt = NM('shirt', '#3a6a40'); shorts = NM('shorts', '#6a4a2a'); hair = '#5a3a1a'
    make_torso(skin, shirt, shorts, belly=0.0, collar=False, buttons=False)
    for s in (-1, 1): box((0.09, 0.04, 0.75), (s * 0.22, -0.4, 1.15), M('#2a2a2a'))   # rihmad ees
    box((0.5, 0.04, 0.08), (0, -0.42, 1.4), M('#2a2a2a')); box((0.06, 0.05, 0.05), (0, -0.44, 1.4), M('#1a1a1a'))   # rinnarihm + pannal
    bp = M('#d04030'); box((0.72, 0.55, 1.15), (0, 0.55, 1.2), bp, bevel=0.06)
    box((0.66, 0.2, 0.35), (0, 0.9, 1.05), M('#a82a20'), bevel=0.04); box((0.5, 0.2, 0.4), (0, 0.92, 1.55), M('#a82a20'), bevel=0.04)   # taskud
    box((0.02, 0.22, 0.3), (0, 0.9, 1.05), M('#1a1a1a')); box((0.02, 0.22, 0.32), (0, 0.92, 1.55), M('#1a1a1a'))   # lukud
    cyl(0.14, 0.72, (0, 0.5, 1.85), M('#3a5a8a'), verts=12, rot=(0, math.pi / 2, 0)); [box((0.02, 0.3, 0.3), (x, 0.5, 1.85), M('#1a1a1a')) for x in (-0.2, 0.2)]   # magamismatt rullis
    cyl(0.06, 0.28, (-0.38, 0.5, 1.1), M('#8fd0ff', rough=0.2), verts=10); cyl(0.05, 0.05, (-0.38, 0.5, 1.27), M('#2a6ad0'), verts=10)                   # veepudel
    cyl(0.07, 0.1, (0.4, 0.55, 0.8), M('#e8e8e0'), verts=10); torus(0.05, 0.012, (0.47, 0.55, 0.8), M('#e8e8e0'), seg=10, rseg=4, rot=(math.pi / 2, 0, 0))   # kruus
    torus(0.08, 0.01, (0.3, 0.86, 1.8), M('#c8ccd4', metallic=0.6), seg=10, rseg=4)   # karabiin
    legL = make_leg(-0.17, skin, shorts, 'boot', sock=True, hairy=True, name='legL'); legR = make_leg(0.17, skin, shorts, 'boot', sock=True, hairy=True, name='legR')
    head, hp = make_head(skin, hair, 'short', beard=True)
    hat = M('#5a7a3a'); hp2 = [cyl(0.34, 0.24, (0, 0, 2.22), hat, verts=14, r2=0.28), cyl(0.6, 0.03, (0, 0, 2.1), hat, verts=16, r2=0.34), torus(0.33, 0.02, (0, 0, 2.14), M('#3a5a2a'), seg=14, rseg=4),
           cyl(0.006, 0.5, (-0.3, -0.12, 1.75), M('#2a2a2a'), verts=4, rot=(0, 0.3, 0)), cyl(0.006, 0.5, (0.3, -0.12, 1.75), M('#2a2a2a'), verts=4, rot=(0, -0.3, 0))]   # pael
    parent(hp2, head)
    armL = make_arm(-0.45, skin, shirt, 'armL', rot=(-0.35, 0, 0.1), sleeve=False); armR = make_arm(0.45, skin, shirt, 'armR', rot=(-0.35, 0, -0.1), sleeve=False)
    for x, emp in ((-0.45, armL), (0.45, armR)):
        pole = [cyl(0.014, 1.5, (x, -0.05, 0.4), M('#8a8f9c', rough=0.3, metallic=0.6), verts=6), cyl(0.03, 0.14, (x, -0.05, 0.62), M('#2a2a2a'), verts=8), cyl(0.05, 0.02, (x, -0.05, -0.3), M('#2a2a2a'), verts=8), box((0.03, 0.14, 0.03), (x, -0.06, 0.72), M('#2a2a2a'))]
        parent(pole, emp)
    export_char('tr_seljakott')

def tr_kaart():
    """Kaarditurist: õlgkübar paelaga, kleit, vöökott, kaamera rihmaga, kõrvarõngad, kingad. (Kaart ise on mängus kilp.)"""
    reset(); random.seed(4)
    skin = NM('skin', '#f5d6b8'); shirt = NM('shirt', '#ff4fa3'); shorts = NM('shorts', '#ff4fa3'); hair = '#e0c070'
    make_torso(skin, shirt, shorts, belly=0.0, buttons=False, belt=False)
    lathe([(0.4, 0.4), (0.42, 0.6), (0.4, 0.78)], 14, (0, 0, 0), shirt)   # kleidi alaosa
    for k in range(8): box((0.03, 0.03, 0.36), (math.cos(k * 0.785) * 0.41, math.sin(k * 0.785) * 0.41, 0.58), M('#d83a88'))   # voldid
    box((0.3, 0.14, 0.2), (-0.28, -0.3, 0.86), M('#ffd23f'), bevel=0.03); box((0.26, 0.02, 0.02), (-0.28, -0.38, 0.9), M('#2a2a2a'))   # vöökott
    torus(0.42, 0.015, (0, 0, 0.8), M('#2a2a2a'), seg=16, rseg=4)
    for s in (-1, 1): box((0.04, 0.02, 0.66), (s * 0.25, -0.42, 1.2), M('#c03030'), rot=(0, s * 0.18, 0))   # kaamerarihm
    box((0.24, 0.12, 0.16), (0, -0.5, 0.9), M('#1a1a1a'), bevel=0.02); cyl(0.05, 0.08, (0, -0.6, 0.9), M('#2a2a2a'), verts=10, rot=(math.pi / 2, 0, 0))
    legL = make_leg(-0.15, skin, shorts, 'dress', sock=False, name='legL'); legR = make_leg(0.15, skin, shorts, 'dress', sock=False, name='legR')
    head, hp = make_head(skin, hair, 'pony')
    parent([torus(0.04, 0.008, (s * 0.36, 0.02, 1.8), M('#e0b64a', metallic=0.7, rough=0.3), seg=10, rseg=4, rot=(0, math.pi / 2, 0)) for s in (-1, 1)], head)   # kõrvarõngad
    hat = M('#f0e0c0'); hp2 = [cyl(0.3, 0.2, (0, 0, 2.28), hat, verts=16, r2=0.28), cyl(0.62, 0.025, (0, 0, 2.18), hat, verts=18), torus(0.31, 0.025, (0, 0, 2.22), M('#c03030'), seg=16, rseg=4), box((0.14, 0.02, 0.1), (0.28, -0.02, 2.24), M('#c03030'))]
    for k in range(6): hp2.append(torus(0.62 - k * 0.06, 0.004, (0, 0, 2.185), M('#d8c8a0'), seg=18, rseg=3))   # õlgede ringid
    parent(hp2, head)
    armL = make_arm(-0.45, skin, shirt, 'armL', rot=(-1.45, 0, 0.35)); armR = make_arm(0.45, skin, shirt, 'armR', rot=(-1.45, 0, -0.35))
    export_char('tr_kaart')

def tr_kohver():
    """Kohvriturist: kaelapadi, päikesesirm, prillid peas, rullkohver kleepsudega, tossud."""
    reset(); random.seed(5)
    skin = NM('skin', '#c98a5a'); shirt = C.material('shirt', (1, 1, 1), rough=0.9, image=pattern_image('stripes', 5)); shorts = NM('shorts', '#2a3a6a'); hair = '#2a2a2a'
    make_torso(skin, shirt, shorts, belly=0.04, buttons=False)
    torus(0.2, 0.09, (0, 0.02, 1.62), M('#6a8ad0'), seg=14, rseg=8)   # kaelapadi
    legL = make_leg(-0.17, skin, shorts, 'sneaker', sock=True, name='legL'); legR = make_leg(0.17, skin, shorts, 'sneaker', sock=True, name='legR')
    head, hp = make_head(skin, hair, 'short')
    vis = M('#40c0e0'); hp2 = [torus(0.37, 0.03, (0, 0, 2.12), M('#f0f0f0'), seg=16, rseg=5), box((0.36, 0.3, 0.02), (0, -0.42, 2.1), vis, bevel=0.01)]
    fr = M('#1a1a1a', rough=0.3)
    for s in (-1, 1): hp2.append(box((0.16, 0.03, 0.1), (s * 0.13, -0.05, 2.3), M('#101418', rough=0.15), rot=(-0.6, 0, 0)))   # prillid pealael
    hp2.append(box((0.4, 0.02, 0.02), (0, -0.02, 2.33), fr))
    parent(hp2, head)
    armR = make_arm(0.45, skin, shirt, 'armR', rot=(-0.4, 0, -0.2)); armL = make_arm(-0.45, skin, shirt, 'armL', rot=(0.3, 0, 0.6))
    # rullkohver vasaku käe küljes (käepide käes)
    kc = M('#d04030', rough=0.5); sk = C.material('stickers', (1, 1, 1), rough=0.8, image=pattern_image('stickers', 5), alpha_clip=True)
    parts = [box((0.55, 0.28, 0.82), (-0.8, 0.1, 0.45), kc, bevel=0.04), box((0.5, 0.01, 0.7), (-0.8, -0.05, 0.45), sk), box((0.5, 0.01, 0.7), (-0.8, 0.25, 0.45), sk),
             box((0.02, 0.3, 0.84), (-0.8, 0.1, 0.45), M('#8a2020')), box((0.57, 0.3, 0.03), (-0.8, 0.1, 0.45), M('#8a2020')),
             box((0.3, 0.1, 0.08), (-0.8, 0.1, 0.9), M('#2a2a2a'), bevel=0.02), cyl(0.012, 0.9, (-0.9, 0.1, 1.2), M('#8a8f9c', metallic=0.6, rough=0.3), verts=6), cyl(0.012, 0.9, (-0.7, 0.1, 1.2), M('#8a8f9c', metallic=0.6, rough=0.3), verts=6), box((0.26, 0.05, 0.05), (-0.8, 0.1, 1.64), M('#2a2a2a'), bevel=0.01)]
    for (x, y) in [(-1.02, 0.02), (-1.02, 0.18), (-0.58, 0.02), (-0.58, 0.18)]: parts.append(cyl(0.05, 0.04, (x, y, 0.05), M('#1a1a1a'), verts=10, rot=(0, math.pi / 2, 0)))
    parts.append(box((0.08, 0.1, 0.12), (-0.55, -0.08, 0.7), M('#e8e8e0'))); parts.append(box((0.06, 0.02, 0.03), (-0.55, -0.14, 0.72), M('#2a2a2a')))   # nimesilt
    parent(parts, armL)
    export_char('tr_kohver')

def tr_giid():
    """Giidi-kuningas: pintsak revääridega, lips, nimesilt paelaga, kõrvaklapp, tõstetud vihmavari, ruupor."""
    reset(); random.seed(6)
    skin = NM('skin', '#f2c9a0'); shirt = NM('shirt', '#2a2a3a'); shorts = NM('shorts', '#2a2a3a'); hair = '#8a8a8a'
    make_torso(skin, shirt, shorts, belly=0.02, collar=False, buttons=False, belt=True)
    box((0.3, 0.06, 0.7), (0, -0.42, 1.2), M(WHITE))                                                     # särk
    for s in (-1, 1): box((0.14, 0.05, 0.5), (s * 0.15, -0.44, 1.28), M('#1e1e2c'), rot=(0, 0, s * 0.35), bevel=0.01)   # reväärid
    box((0.09, 0.04, 0.48), (0, -0.455, 1.18), M('#c03030'), bevel=0.01); box((0.11, 0.05, 0.08), (0, -0.46, 1.45), M('#c03030'))   # lips
    for s in (-1, 1): box((0.01, 0.02, 0.6), (s * 0.1, -0.44, 1.25), M('#2a6ad0'), rot=(0, 0, s * 0.12))    # pael
    box((0.24, 0.03, 0.16), (0, -0.46, 0.98), M(WHITE), bevel=0.01); box((0.18, 0.01, 0.03), (0, -0.48, 1.0), M('#2a6ad0')); box((0.16, 0.01, 0.02), (0, -0.48, 0.95), M('#1a1a1a'))   # nimesilt
    for s in (-1, 1): sphere(0.03, (s * 0.35, -0.02, 1.5), M('#c8ccd4', metallic=0.6), 6, 4)   # pintsaku nööbid
    legL = make_leg(-0.17, skin, shorts, 'dress', sock=False, name='legL'); legR = make_leg(0.17, skin, shorts, 'dress', sock=False, name='legR')
    parent([cyl(0.14, 0.3, (-0.17, 0, 0.3), shorts, verts=10, r2=0.13)], legL); parent([cyl(0.14, 0.3, (0.17, 0, 0.3), shorts, verts=10, r2=0.13)], legR)   # pikad püksid
    head, hp = make_head(skin, hair, 'grey', glasses='sun')
    hp2 = [torus(0.05, 0.012, (-0.38, 0.02, 1.9), M('#1a1a1a'), seg=8, rseg=4, rot=(0, math.pi / 2, 0)), cyl(0.012, 0.16, (-0.36, -0.1, 1.82), M('#1a1a1a'), verts=4, rot=(0.9, 0, 0.3))]   # kõrvaklapp + mikrofon
    parent(hp2, head)
    armR = make_arm(0.45, skin, shirt, 'armR', rot=(-2.7, 0, -0.15)); armL = make_arm(-0.45, skin, shirt, 'armL', rot=(-1.6, 0, 0.4))
    # vihmavari (parem käsi, tõstetud): vars + kuppel + ribid + käepide
    um = [cyl(0.014, 1.5, (0.45, 0, 0.1), M('#2a2a2a'), verts=8), torus(0.06, 0.014, (0.45, 0, 0.66), M('#6a4a2a'), seg=10, rseg=4, rot=(0, math.pi / 2, 0)),
          cone(0.95, 0.4, (0.45, 0, -0.6), M('#ff4040'), verts=12), sphere(0.03, (0.45, 0, -0.9), M('#2a2a2a'), 6, 4)]
    um[2].rotation_euler = (math.pi, 0, 0)
    for k in range(12):
        a = k / 12 * math.pi * 2
        um.append(box((0.015, 0.95, 0.015), (0.45 + math.sin(a) * 0.47, math.cos(a) * 0.47, -0.55), M('#2a2a2a'), rot=(0.4, 0, -a)))
        um.append(box((0.015, 0.95, 0.015), (0.45 + math.sin(a + 0.26) * 0.47, math.cos(a + 0.26) * 0.47, -0.55), M('#ffffff'), rot=(0.4, 0, -a - 0.26)))
    parent(um, armR)
    mg = [cyl(0.05, 0.16, (-0.45, -0.12, 0.6), M('#2a2a2a'), verts=10, rot=(math.pi / 2, 0, 0)), cyl(0.22, 0.34, (-0.45, -0.38, 0.6), M('#ffd23f'), verts=14, rot=(math.pi / 2, 0, 0), r2=0.08), torus(0.22, 0.02, (-0.45, -0.55, 0.6), M('#2a2a2a'), seg=14, rseg=4, rot=(math.pi / 2, 0, 0)),
          box((0.05, 0.08, 0.04), (-0.45, -0.1, 0.66), M('#c03030')), cyl(0.06, 0.06, (-0.45, -0.22, 0.6), M('#1a1a1a'), verts=10, rot=(math.pi / 2, 0, 0))]
    parent(mg, armL)
    export_char('tr_giid')

def tr_kajakas():
    """Kajakas: valge keha, hallid tiivad, kollane nokk punase täpiga, ujulestad."""
    reset(); random.seed(7)
    w = M('#f4f4f2'); g = M('#b8bec8'); y = M('#ffb020'); d = M('#3a3a3a')
    body = sphere(0.32, (0, 0, 0.38), w, 14, 8, scale=(1, 1.55, 0.9))
    sphere(0.18, (0, -0.42, 0.62), w, 12, 8); cyl(0.12, 0.2, (0, -0.25, 0.5), w, verts=10, rot=(0.9, 0, 0))   # pea + kael
    cone(0.05, 0.24, (0, -0.68, 0.6), y, verts=8); sphere(0.018, (-0.03, -0.72, 0.58), M('#d02020'), 6, 4)
    [sphere(0.03, (s * 0.12, -0.5, 0.68), d, 6, 4) for s in (-1, 1)]
    for s in (-1, 1):
        wing = box((0.55, 0.32, 0.05), (s * 0.4, 0.05, 0.5), g, bevel=0.02); wing.rotation_euler = (0, s * -0.25, s * 0.15)
        for k in range(5): box((0.12, 0.05, 0.02), (s * (0.55 + k * 0.03), 0.18 + k * 0.02, 0.45 - k * 0.02), M('#3a3a3a' if k < 2 else '#a0a6b0'), rot=(0, s * -0.25, s * 0.15))   # tiivaotsad
    box((0.24, 0.3, 0.04), (0, 0.5, 0.38), M('#3a3a3a')); box((0.2, 0.2, 0.05), (0, 0.42, 0.4), w)   # saba
    legs = []
    for x in (-0.09, 0.09):
        e = empty('legL' if x < 0 else 'legR', (x, 0.05, 0.12)); p = [cyl(0.02, 0.2, (x, 0.05, 0.1), y, verts=6), box((0.14, 0.18, 0.02), (x, -0.02, 0.01), y, bevel=0.01)]
        parent(p, e); legs.append(e)
    head = empty('head', (0, -0.42, 0.62))
    export_char('tr_kajakas')

def build_turist():
    for f in (tr_selfie, tr_kaamera, tr_seljakott, tr_kaart, tr_kohver, tr_giid, tr_kajakas): f()
