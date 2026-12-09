"""Liigutatavate osadega mudelid: tükid rühmadeks, rühma origin pöördepunkti, kogu mudel pööratakse ninaga glTF +Z poole."""
import bpy, math, os
from mathutils import Vector, Matrix
from props import *

class Rig:
    def __init__(self): self.groups = []; self.mark = len(PARTS); self.empties = []
    def take(self):
        objs = PARTS[self.mark:]; self.mark = len(PARTS); return objs
    def group(self, name, origin=(0, 0, 0)):
        """Kõik pärast eelmist group()-i tehtud tükid → üks objekt nimega name, origin = pöördepunkt."""
        objs = self.take()
        if objs: self.groups.append((name, objs, Vector(origin)))
    def empty(self, name, loc):
        e = bpy.data.objects.new(name, None); e.location = loc; bpy.context.collection.objects.link(e); self.empties.append(e); return e

def _join(name, objs, origin):
    for o in objs:
        if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1: bpy.ops.object.join()
    o = bpy.context.object; o.name = name
    bpy.context.scene.cursor.location = origin
    bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
    return o

def export_rig(key, rig, nose='+X', parents=None):
    """nose: mis suunas mudeli nina ehitati ('+X' autode moodi või '-Y' tegelaste moodi). Eksport pöörab nina glTF +Z poole.
    parents: {lapse_nimi: vanema_nimi} – hierarhia (nt käsi → õlg)."""
    rig.group('_rest')
    objs = {}
    for (name, parts, origin) in rig.groups:
        if name in objs: name = name + '_'
        objs[name] = _join(name, parts, origin)
    if '_rest' in objs: objs['_rest'].name = 'body'; objs['body'] = objs.pop('_rest')
    allo = list(objs.values()) + rig.empties
    R = Matrix.Rotation(-math.pi / 2, 4, 'Z') if nose == '+X' else Matrix.Identity(4)
    for o in allo: o.matrix_world = R @ o.matrix_world
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs.values(): o.select_set(True)
    bpy.context.view_layer.objects.active = list(objs.values())[0]
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for e in rig.empties: e.rotation_euler = (0, 0, 0)
    named = {o.name: o for o in allo}
    for c, p in (parents or {}).items():
        if c in named and p in named:
            ch, pa = named[c], named[p]; mw = ch.matrix_world.copy(); ch.parent = pa; ch.matrix_world = mw
    bpy.ops.object.select_all(action='SELECT')
    os.makedirs(OUT, exist_ok=True); path = os.path.join(OUT, key + '.glb')
    kw = dict(filepath=path, export_format='GLB', export_animations=False, export_apply=True, export_yup=True, export_skins=False, export_morph=False, export_image_format='AUTO')
    try: bpy.ops.export_scene.gltf(**kw)
    except TypeError:
        kw.pop('export_image_format', None); bpy.ops.export_scene.gltf(**kw)
    tris = sum(len(p.vertices) - 2 for o in objs.values() for p in o.data.polygons)
    print(f'GLB {key}: {round(os.path.getsize(path)/1024)} kB, {tris} tri, osad: {sorted(named)}')
    return path

def wheel(x, y, r, w, tire='#1a1a1a', rim='#c8ccd4', spokes=5, tread=14, axle='Y', hub='#3a3f48', rimr=None):
    """Ratas (telg Y – autode moodi nina +X). Tagastab keskpunkti."""
    tm = M(tire, rough=0.9); trm = M('#111111', rough=0.95); rm = M(rim, rough=0.35, metallic=0.7); hm = M(hub)
    rr = rimr or r * 0.58; sy = 1 if y > 0 else -1
    cyl(r, w, (x, y, r), tm, verts=18, rot=(math.pi / 2, 0, 0), bevel=0.04)
    for k in range(tread):
        a = k / tread * math.pi * 2
        box((0.08 * r / 0.4, w + 0.02, 0.035), (x + math.cos(a) * r, y, r + math.sin(a) * r), trm, rot=(0, -a, 0))
    cyl(rr, w + 0.04, (x, y, r), rm, verts=12, rot=(math.pi / 2, 0, 0))
    cyl(rr * 0.4, w + 0.1, (x, y, r), hm, verts=8, rot=(math.pi / 2, 0, 0))
    for k in range(spokes):
        a = k / spokes * math.pi * 2
        box((0.06, 0.04, rr * 0.9), (x + math.cos(a) * rr * 0.5, y + sy * (w / 2 + 0.03), r + math.sin(a) * rr * 0.5), rm, rot=(0, -a, 0))
    return (x, y, r)
