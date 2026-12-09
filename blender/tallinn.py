"""Päris Tallinn areeniks: Maa-ameti LOD2 hooned (OBJ) + ortofoto (WMS) → models/opt/t_<key>.glb + src/city_<key>.json
Käivita: python3 blender/tallinn.py <key> <E> <N> [cells=30] [ctx=300]
  E,N = L-EST97 (EPSG:3301) keskpunkt; cells = areeni külg 4 m ruutudes; ctx = konteksti raadius meetrites (hooned + ortofoto).
Mängu koordinaadid: x = E − cE, z = −(N − cN), y = Z − z0 (z0 = areeni maapinna kõrgus). 1 ühik = 1 m.
Andmed: "Hoonete ruumiandmed: Maa- ja Ruumiamet 2026", ortofoto: Maa- ja Ruumiamet (avaandmete litsents)."""
import sys, os, json, math, random, hashlib, urllib.request
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCR = os.environ.get('TLN_DIR', '/tmp/claude-0/-home-claude/69237d10-a14a-5754-ae36-cb37f43e84d4/scratchpad/tln')
OBJ = os.path.join(SCR, 'hooned_lod2-Tallinn.obj'); FWT = os.path.join(SCR, 'hooned_lod2-Tallinn.fwt')
key = sys.argv[1]; cE = float(sys.argv[2]); cN = float(sys.argv[3])
CELLS = int(sys.argv[4]) if len(sys.argv) > 4 else 30; CTX = float(sys.argv[5]) if len(sys.argv) > 5 else 300
TILE = 4.0; HALF = CELLS * TILE / 2

# ---------------- OBJ nihe (.fwt) ----------------
fw = [l.split() for l in open(FWT) if l.strip()]
offE, offN, offZ = float(fw[0][3]), float(fw[1][3]), float(fw[2][3])
# lokaalne kast OBJ-i koordinaatides
lx0, lx1 = cE - CTX - offE, cE + CTX - offE; ly0, ly1 = cN - CTX - offN, cN + CTX - offN

# ---------------- OBJ parsimine (ainult kasti sees olevad hooned) ----------------
print('loen OBJ …')
verts = []; buildings = {}; cur = None
with open(OBJ) as f:
    for line in f:
        if line.startswith('v '):
            p = line.split(); verts.append((float(p[1]), float(p[2]), float(p[3])))
        elif line.startswith('usemtl'):
            cur = line.split()[1]; buildings.setdefault(cur, [])
        elif line.startswith('f '):
            idx = [int(t.split('/')[0]) - 1 for t in line.split()[1:]]
            buildings[cur].append(idx)
V = np.array(verts, dtype=np.float64)
sel = {}
for b, faces in buildings.items():
    ids = sorted({i for fc in faces for i in fc})
    pts = V[ids]; mx, my = pts[:, 0].mean(), pts[:, 1].mean()
    if lx0 <= mx <= lx1 and ly0 <= my <= ly1: sel[b] = faces
print('hooneid kastis:', len(sel), '/', len(buildings))

# ---------------- maapinna kõrgus ----------------
def base_z(faces):
    return min(V[i][2] for fc in faces for i in fc)
def centroid(faces):
    ids = sorted({i for fc in faces for i in fc}); p = V[ids]; return float(p[:, 0].mean()), float(p[:, 1].mean())
inside = [b for b in sel if abs(centroid(sel[b])[0] - (cE - offE)) < HALF + 20 and abs(centroid(sel[b])[1] - (cN - offN)) < HALF + 20]
z0 = float(np.median([base_z(sel[b]) for b in inside])) if inside else float(np.median([base_z(f) for f in sel.values()]))
print('z0 (areeni maapind, OBJ z):', round(z0, 2), '→ abs', round(z0 + offZ, 2))

# ---------------- kõrgusväli hoonete jalamitest (IDW), areenis lame ----------------
samples = [(*centroid(f), base_z(f)) for f in sel.values()]
S = np.array(samples)
def terrain(x, y):
    """Kõrgus OBJ-koordinaadis (x,y) → OBJ z. Areenis (+ 12 m serv) lame z0, kaugemal IDW hoonete jalamitest."""
    gx, gy = x - (cE - offE), y - (cN - offN)
    d = np.hypot(S[:, 0] - x, S[:, 1] - y); w = 1.0 / (d * d + 25.0)
    idw = float((w * S[:, 2]).sum() / w.sum())
    m = max(abs(gx), abs(gy)); t = min(1.0, max(0.0, (m - HALF) / 40.0)); t = t * t * (3 - 2 * t)
    return z0 * (1 - t) + idw * t

# ---------------- hoonete geomeetria mängu koordinaatides ----------------
def h(s): return int(hashlib.md5(s.encode()).hexdigest()[:8], 16)
WALLS = ['#e8d8b0', '#f0e2c0', '#e6c98a', '#d9b98a', '#efe9dc', '#dfd2b8', '#c9d9c0', '#e2c7c0', '#d8c8a8', '#f2dca8', '#cfd6d8', '#e4d4a4']
ROOFS = ['#b4553a', '#a84e36', '#c06040', '#9a4a34', '#7a6a60', '#6a5a52', '#b25a3c']
def newell(poly):
    n = np.zeros(3)
    for i in range(len(poly)):
        a = poly[i]; b = poly[(i + 1) % len(poly)]
        n[0] += (a[1] - b[1]) * (a[2] + b[2]); n[1] += (a[2] - b[2]) * (a[0] + b[0]); n[2] += (a[0] - b[0]) * (a[1] + b[1])
    l = np.linalg.norm(n); return n / l if l > 0 else n
bverts = []; bfaces = []; bmat = []   # ühine mesh: (x,y,z Blender = E-ofs, N-ofs, up)
footprints = []   # (poly2d mängu koordinaatides, building)
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union
for b, faces in sel.items():
    cx, cy = centroid(faces); bz = base_z(faces)
    gx, gy = cx - (cE - offE), cy - (cN - offN)
    in_arena = abs(gx) < HALF + 6 and abs(gy) < HALF + 6
    tz = z0 if in_arena else terrain(cx, cy)
    shift = tz - bz                                  # hoone jalam maapinnale
    wall_c = WALLS[h(b) % len(WALLS)]; roof_c = ROOFS[h(b + 'r') % len(ROOFS)]
    polys2d = []
    for fc in faces:
        P = [V[i] for i in fc]; n = newell(P)
        roof = abs(n[2]) > 0.35
        base = len(bverts)
        for p in P:
            zz = p[2] + shift
            if abs(p[2] - bz) < 0.05: zz -= 1.5     # jalami tipud 1,5 m maa alla (peidab vuugid)
            bverts.append((p[0] - (cE - offE), p[1] - (cN - offN), zz - z0))
        bfaces.append(list(range(base, base + len(P)))); bmat.append(('roof', roof_c) if roof else ('wall', wall_c))
        if roof:
            try:
                pg = Polygon([(p[0] - (cE - offE), p[1] - (cN - offN)) for p in P])
                if pg.is_valid and pg.area > 0.2: polys2d.append(pg)
            except Exception: pass
    if polys2d:
        try: footprints.append((unary_union(polys2d).buffer(0.05), b))
        except Exception: pass
print('tahke:', len(bfaces), 'jalajälgi:', len(footprints))

# ---------------- kaart (4 m) + täpsed takistused (1 m ribad) ----------------
# mängu x = gx (ida), z = -gy (lõuna); tileX(c)=(c-(W-1)/2)*4, tileZ(r)=(r-(H-1)/2)*4
arena_fps = [(fp, b) for fp, b in footprints if fp.intersects(sbox(-HALF - 8, -HALF - 8, HALF + 8, HALF + 8))]
union = unary_union([fp for fp, _ in arena_fps]) if arena_fps else None
def covered(x, z):   # mängu koordinaat → kas hoone all
    return bool(union is not None and union.contains(__import__('shapely.geometry', fromlist=['Point']).Point(x, -z)))
from shapely.geometry import Point
def cover_frac(cx, cz, size):
    if union is None: return 0.0
    cell = sbox(cx - size / 2, -cz - size / 2, cx + size / 2, -cz + size / 2)
    return union.intersection(cell).area / (size * size)
rows = []
for r in range(CELLS):
    row = ''
    for c in range(CELLS):
        x = (c - (CELLS - 1) / 2) * TILE; z = (r - (CELLS - 1) / 2) * TILE
        row += 'H' if cover_frac(x, z, TILE) > 0.42 else '.'
    rows.append(row)
# täpsed takistused: 1 m raster → ridade kaupa ribad
obst = []
N1 = int(CELLS * TILE)
grid = np.zeros((N1, N1), dtype=bool)
for i in range(N1):
    z = -HALF + i + 0.5
    for j in range(N1):
        x = -HALF + j + 0.5
        grid[i, j] = union is not None and union.contains(Point(x, -z))
for i in range(N1):
    j = 0
    while j < N1:
        if grid[i, j]:
            k = j
            while k < N1 and grid[i, k]: k += 1
            obst.append([round(-HALF + (j + k) / 2, 2), round(-HALF + i + 0.5, 2), k - j, 1])
            j = k
        else: j += 1
# ribade liitmine vertikaalselt (sama x-vahemik järjestikustel ridadel)
merged = []
for o in sorted(obst, key=lambda o: (o[0], o[2], o[1])):
    if merged and merged[-1][0] == o[0] and merged[-1][2] == o[2] and abs(merged[-1][1] + merged[-1][3] / 2 - (o[1] - 0.5)) < 1e-6:
        m = merged[-1]; m[3] += 1; m[1] += 0.5
    else: merged.append(list(o))
print('kaardi H-ruute:', sum(r.count('H') for r in rows), 'takistusribasid:', len(obst), '→ liidetud', len(merged))

# ---------------- spawnid ja esemed kaardile ----------------
random.seed(h(key))
def openc(r, c): return 0 <= r < CELLS and 0 <= c < CELLS and rows[r][c] == '.'
def free_ring(depth):
    out = []
    for r in range(CELLS):
        for c in range(CELLS):
            if rows[r][c] == '.' and (r < depth or c < depth or r >= CELLS - depth or c >= CELLS - depth) and sum(openc(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 3: out.append((r, c))
    return out
grid_rows = [list(r) for r in rows]
mid = CELLS // 2
# mängijad: vaba ruut keskpunkti lähedal
best = min(((r, c) for r in range(CELLS) for c in range(CELLS) if rows[r][c] == '.'), key=lambda rc: abs(rc[0] - mid) + abs(rc[1] - mid))
grid_rows[best[0]][best[1]] = '1';
for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
    if openc(best[0] + dr, best[1] + dc): grid_rows[best[0] + dr][best[1] + dc] = '2'; break
ring = free_ring(2); random.shuffle(ring)
E = []
for rc in ring:
    if all(abs(rc[0] - e[0]) + abs(rc[1] - e[1]) > 8 for e in E): E.append(rc)
    if len(E) >= 6: break
for r, c in E: grid_rows[r][c] = 'E'
# tünnid/kastid hoonete kõrval
cands = [(r, c) for r in range(2, CELLS - 2) for c in range(2, CELLS - 2) if rows[r][c] == '.' and any(rows[r + dr][c + dc] == 'H' for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))) and abs(r - best[0]) + abs(c - best[1]) > 3]
random.shuffle(cands); placed = []
for rc in cands:
    if all(abs(rc[0] - p[0]) + abs(rc[1] - p[1]) > 4 for p in placed): placed.append(rc)
    if len(placed) >= 8: break
for i, (r, c) in enumerate(placed): grid_rows[r][c] = 'B' if i < 6 else '^'
# aardekoht
op = [(r, c) for r in range(CELLS) for c in range(CELLS) if grid_rows[r][c] == '.' and abs(r - best[0]) + abs(c - best[1]) > 5]
if op: r, c = random.choice(op); grid_rows[r][c] = '$'
rows = [''.join(r) for r in grid_rows]
print('\n'.join(rows))

# ---------------- puud (Maa-ameti üksikpuud, gpkg) ----------------
trees = []
import glob as _glob, sqlite3, struct
gp = _glob.glob(os.path.join(SCR, 'veg', '*.gpkg'))
if gp:
    con = sqlite3.connect(gp[0])
    for (blob, typ, hgt, crown) in con.execute("select Shape, puutyyp, korgus, puukroon from yksikpuud_keskpunkt"):
        flags = blob[3]; env = (flags >> 1) & 7; hdr = 8 + (0, 32, 48, 48, 64)[env]
        x, y = struct.unpack_from('<dd', blob, hdr + 5)
        gx, gy = x - cE, y - cN
        if abs(gx) > CTX or abs(gy) > CTX: continue
        tz = terrain(x - offE, y - offN) - z0 if max(abs(gx), abs(gy)) > HALF else 0.0
        trees.append([round(gx, 1), round(-gy, 1), round(float(hgt or 8), 1), round(float(crown or 5), 1), 'O' if (typ or '').startswith('Okas') else 'L', round(tz, 1)])
    print('puid:', len(trees))

# ---------------- ortofoto ----------------
ortho = os.path.join(SCR, f'ortho_{key}.jpg')
if not os.path.exists(ortho):
    px = int(min(4000, CTX * 2 * 5))
    url = (f'https://kaart.maaamet.ee/wms/fotokaart?service=WMS&version=1.1.1&request=GetMap&layers=EESTIFOTO&styles=&srs=EPSG:3301'
           f'&bbox={cE-CTX},{cN-CTX},{cE+CTX},{cN+CTX}&width={px}&height={px}&format=image/jpeg')
    print('laen ortofotot', px, 'px …'); urllib.request.urlretrieve(url, ortho)

# ---------------- Blender: mesh + maapind + eksport ----------------
import bpy, bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
C.reset()
mats = {}
def mat(kind, col):
    k = (kind, col)
    if k not in mats:
        mats[k] = C.material(f'{kind}_{col[1:]}', C.rgb(col), rough=0.9 if kind == 'wall' else 0.8)
    return mats[k]
me = bpy.data.meshes.new('hooned')
me.from_pydata([tuple(v) for v in bverts], [], bfaces)
ob = bpy.data.objects.new('hooned', me); bpy.context.collection.objects.link(ob)
mat_index = {}
for kind, col in bmat:
    if (kind, col) not in mat_index:
        mat_index[(kind, col)] = len(ob.data.materials); ob.data.materials.append(mat(kind, col))
for p, mc in zip(me.polygons, bmat): p.material_index = mat_index[mc]
me.validate(); me.update()
bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
if not me.uv_layers: me.uv_layers.new(name='UVMap')
# maapind: kõrgusväli 6 m sammuga, ortofoto UV
img = C.load_image(ortho)
gm = C.material('ortho', (1, 1, 1), rough=0.95, image=img)
step = 6.0; n = int(CTX * 2 / step) + 1
gv = []; gf = []; guv = []
for i in range(n):
    for j in range(n):
        x = -CTX + j * step; y = -CTX + i * step
        zz = terrain(x + (cE - offE), y + (cN - offN)) - z0
        gv.append((x, y, zz - 0.02))
for i in range(n - 1):
    for j in range(n - 1):
        a = i * n + j; gf.append([a, a + 1, a + n + 1, a + n])
gme = bpy.data.meshes.new('maapind'); gme.from_pydata(gv, [], gf); gob = bpy.data.objects.new('maapind', gme); bpy.context.collection.objects.link(gob)
gob.data.materials.append(gm)
uv = gme.uv_layers.new(name='UVMap')
for poly in gme.polygons:
    for li in poly.loop_indices:
        vi = gme.loops[li].vertex_index; x, y, _ = gv[vi]
        uv.data[li].uv = ((x + CTX) / (2 * CTX), (y + CTX) / (2 * CTX))
gme.update()
# eksport
out = os.path.join(ROOT, 'models', 'opt', f't_{key}.glb')
bpy.ops.object.select_all(action='SELECT')
kw = dict(filepath=out, export_format='GLB', export_animations=False, export_apply=True, export_yup=True, export_skins=False, export_morph=False, export_image_format='JPEG')
try: bpy.ops.export_scene.gltf(**kw)
except TypeError:
    kw.pop('export_image_format'); bpy.ops.export_scene.gltf(**kw)
tris = sum(len(p.vertices) - 2 for p in me.polygons) + len(gf) * 2
print(f'GLB t_{key}: {round(os.path.getsize(out)/1024)} kB, {tris} tri')
# andmefail mängule
data = {'key': key, 'name': os.environ.get('CITY_NAME'), 'cells': CELLS, 'ctx': CTX, 'E': cE, 'N': cN, 'z0': round(z0 + offZ, 2), 'map': rows, 'obst': merged, 'trees': trees,
        'buildingsArena': len(arena_fps), 'buildingsAll': len(sel)}
json.dump(data, open(os.path.join(ROOT, 'src', f'city_{key}.json'), 'w'), ensure_ascii=False)
print('JSON:', f'src/city_{key}.json')
