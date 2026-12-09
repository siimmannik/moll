"""Paberinukk: lapse joonistus (RGBA PNG) → õhuke 3D-kuju + armatuur + animatsioonid → GLB.
Käivita: python3 blender/paper.py kapi   (või kõik: python3 blender/paper.py all)
Spetsid (luud normeeritud pildikoordinaatides: u 0..1 vasakult, v 0..1 ülevalt) on all CHARS-is.
"""
import sys, os, math
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt
import common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHARS = {
    'kapi': dict(prefix='Kapi_', png='joonistused/kapi.png', height=2.1, thick=0.12,
        bones=[('root', (0.5, 1.0), (0.5, 0.74)), ('spine', (0.5, 0.74), (0.5, 0.42), 'root'), ('head', (0.5, 0.42), (0.55, 0.04), 'spine'),
               ('arm_l', (0.22, 0.76), (0.1, 0.95), 'spine'), ('arm_r', (0.74, 0.8), (0.86, 0.98), 'spine'),
               ('leg_l', (0.36, 0.86), (0.34, 1.0), 'root'), ('leg_r', (0.6, 0.86), (0.62, 1.0), 'root')],
        radii=dict(root=0.3, spine=0.42, head=0.36, arm_l=0.1, arm_r=0.1, leg_l=0.09, leg_r=0.09),
        anim=dict(paper=True, bounce=0.12, raise_=1.2)),
    'kild': dict(prefix='Kild_', png='joonistused/kild.png', height=2.2, thick=0.12,
        bones=[('root', (0.5, 1.0), (0.5, 0.74)), ('spine', (0.5, 0.74), (0.5, 0.36), 'root'), ('head', (0.5, 0.36), (0.5, 0.02), 'spine'),
               ('arm_l', (0.18, 0.55), (0.03, 0.58), 'spine'), ('arm_r', (0.82, 0.58), (0.97, 0.62), 'spine'),
               ('leg_l', (0.25, 0.82), (0.22, 1.0), 'root'), ('leg_r', (0.7, 0.82), (0.72, 1.0), 'root')],
        radii=dict(root=0.3, spine=0.42, head=0.36, arm_l=0.1, arm_r=0.1, leg_l=0.12, leg_r=0.12),
        anim=dict(paper=True, bounce=0.1, raise_=1.6)),
    'vikat': dict(prefix='Vikat_', png='joonistused/vikat.png', height=2.3, thick=0.12,
        bones=[('root', (0.56, 1.0), (0.56, 0.72)), ('spine', (0.56, 0.72), (0.6, 0.5), 'root'), ('head', (0.6, 0.5), (0.62, 0.1), 'spine'),
               ('arm_l', (0.4, 0.62), (0.27, 0.58), 'spine'), ('arm_r', (0.8, 0.62), (0.95, 0.66), 'spine'),
               ('weapon', (0.4, 0.55), (0.45, 0.14), 'spine'),
               ('leg_l', (0.42, 0.86), (0.4, 1.0), 'root'), ('leg_r', (0.7, 0.86), (0.74, 1.0), 'root')],
        radii=dict(root=0.32, spine=0.36, head=0.32, arm_l=0.08, arm_r=0.1, weapon=0.2, leg_l=0.12, leg_r=0.12),
        anim=dict(paper=True, bounce=0.1, raise_=0.5, weapon=True)),
}

def prep_texture(png_in, png_out, scale=1.5):
    """Suurenda veidi ja vähenda värve (väiksem fail GLB sees)."""
    from PIL import Image, ImageFilter
    im = Image.open(png_in).convert('RGBA')
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    rgb = im.convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    a = im.getchannel('A')
    q = rgb.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).convert('RGB')
    out = q.copy(); out.putalpha(a)
    # palett + alfa → PNG (RGBA 8-bit, kuid vähe värve → pakib hästi)
    out.save(png_out, optimize=True)
    return out.size

def build(name, spec):
    C.reset()
    png_src = os.path.join(ROOT, spec['png'])
    tex_path = os.path.join(ROOT, 'joonistused', 'tex_' + name + '.png')
    W, H = prep_texture(png_src, tex_path)
    rgba = cv2.imread(tex_path, cv2.IMREAD_UNCHANGED)
    alpha = rgba[:, :, 3]
    mask = (alpha > 110).astype(np.uint8)
    # kontuur → polügon (pikslites)
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cnt = max(cnts, key=cv2.contourArea)
    poly = cv2.approxPolyDP(cnt, 1.6, True)[:, 0, :].astype(np.float64)   # N x 2
    if len(poly) < 8:
        raise SystemExit('kontuur liiga lihtne')
    # sisemised punktid võrgul (deformatsiooni jaoks), servast eemal
    dist = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    step = max(6, int(H / 22))
    inner = [(x, y) for y in range(step // 2, H, step) for x in range(step // 2, W, step) if dist[y, x] > step * 0.55]
    k = spec['height'] / H
    thick = spec['thick']
    def to3(px, py, y):
        return Vector(((px - W / 2) * k, y, (H - py) * k))
    verts2d = [Vector((float(p[0]), float(p[1]))) for p in poly] + [Vector((float(x), float(y))) for x, y in inner]
    res = delaunay_2d_cdt(verts2d, [], [list(range(len(poly)))], 1, 1e-4)
    v2, faces = res[0], res[2]
    n = len(v2)
    bm = bmesh.new()
    front = [bm.verts.new(to3(v.x, v.y, -thick / 2)) for v in v2]
    back = [bm.verts.new(to3(v.x, v.y, thick / 2)) for v in v2]
    bm.verts.ensure_lookup_table()
    uv_layer = bm.loops.layers.uv.new('UVMap')
    def set_uv(face, mirror):
        for loop in face.loops:
            vi = loop.vert.index
            p = v2[vi if vi < n else vi - n]
            u = p.x / W; vv = 1.0 - p.y / H
            loop[uv_layer].uv = (1.0 - u if mirror else u, vv)
    ff = []
    for f in faces:
        try:
            fa = bm.faces.new([front[i] for i in f]); fa.material_index = 0; ff.append((fa, False))
            fb = bm.faces.new([back[i] for i in reversed(f)]); fb.material_index = 0; ff.append((fb, True))
        except ValueError:
            pass
    # küljed piki kontuuri (esimesed len(poly) punkti on kontuur, järjestus säilib)
    npoly = len(poly)
    # kontuuri servad CDT väljundis: leia orig-indeksite kaudu
    orig = res[3]  # iga väljundpunkti algsed indeksid
    idx_of = {}
    for i, lst in enumerate(orig):
        for o in lst: idx_of[o] = i
    ring = [idx_of[i] for i in range(npoly)]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        try:
            fs = bm.faces.new([front[a], front[b], back[b], back[a]]); fs.material_index = 1
            for loop in fs.loops: loop[uv_layer].uv = (0.5, 0.5)
        except ValueError:
            pass
    bm.verts.index_update(); bm.faces.index_update()
    for fa, mirror in ff:
        set_uv(fa, mirror)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(spec['prefix'] + 'Paper')
    bm.to_mesh(me); bm.free()
    obj = bpy.data.objects.new(spec['prefix'] + 'Body', me)
    bpy.context.collection.objects.link(obj)
    # materjalid
    img = bpy.data.images.load(tex_path); img.pack()
    mat = C.material(name + '_paper', (1, 1, 1), rough=0.9, image=img, alpha_clip=True)
    opaque = rgba[alpha > 200][:, :3].astype(np.float32) / 255  # BGR
    mean = opaque.mean(axis=0)[::-1] * 0.55
    edge = C.material(name + '_edge', tuple(C.rgb('#%02x%02x%02x' % tuple(int(c * 255) for c in mean))), rough=0.95)
    obj.data.materials.append(mat); obj.data.materials.append(edge)
    for p in me.polygons: p.use_smooth = False
    # armatuur (u,v → Blender)
    bones = []
    for b in spec['bones']:
        nm, h, t = b[0], b[1], b[2]; parent = b[3] if len(b) > 3 else None
        bones.append(dict(name=nm, head=((h[0] - 0.5) * W * k, 0, (1 - h[1]) * spec['height']),
                          tail=((t[0] - 0.5) * W * k, 0, (1 - t[1]) * spec['height']), parent=parent))
    arm = C.make_armature(name, bones)
    radii = {b: r * spec['height'] for b, r in spec['radii'].items()}
    C.bind(obj, arm, C.soft_groups(obj, bones, radii))
    P = dict(spec['anim']); P['raise'] = P.pop('raise_', 2.0)
    C.build_animations(arm, P)
    out = os.path.join(ROOT, 'models', 'opt', name + '_paper.glb')
    C.export_glb(out)
    C.save_blend(os.path.join(ROOT, 'blender', 'out', name + '_paper.blend'))
    print(name, 'polügon', len(poly), 'punkte', n, 'kolmnurki', len(faces), 'tekstuur', W, 'x', H)

if __name__ == '__main__':
    which = sys.argv[1:] or ['all']
    for nm in (CHARS if which == ['all'] else which):
        build(nm, CHARS[nm])
