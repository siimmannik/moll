"""Ühine Blender-teek MÖLLi tegelaste jaoks (bpy 4.2+/5.0, töötab ka `pip install bpy` moodulina).
Armatuur, kaalud, protseduurilised animatsioonid ja GLB eksport – ühesugused kõigile tegelastele.

Koordinaadid: Blenderi Z = üles, tegelane vaatab -Y suunas (glTF-is +Z = mängu 'facing' 0). Kõrgus ~2.2 ühikut.
Luud: root (jalad→puus), spine (puus→rind), head, arm_l, arm_r, leg_l, leg_r, weapon (valikuline).
"""
import bpy, math, os
from mathutils import Vector, Matrix, Quaternion

FPS = 24
BONES_STD = ['root', 'spine', 'head', 'arm_l', 'arm_r', 'leg_l', 'leg_r', 'weapon']

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.frame_start = 0

# ---------------------------------------------------------------- materjalid
def material(name, color, rough=0.85, emissive=None, emit_strength=0.0, image=None, alpha_clip=False, metallic=0.0, emissive_image=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metallic
    if 'Specular IOR Level' in bsdf.inputs:
        bsdf.inputs['Specular IOR Level'].default_value = 0.3
    if emissive:
        bsdf.inputs['Emission Color'].default_value = (*emissive, 1.0)
        bsdf.inputs['Emission Strength'].default_value = emit_strength
    if image is not None:
        tex = m.node_tree.nodes.new('ShaderNodeTexImage')
        tex.image = image
        tex.interpolation = 'Linear'
        m.node_tree.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
        if alpha_clip:
            # glTF eksportija tunneb Math(GREATER_THAN) alfa-teel ära kui alphaMode=MASK (alphaCutoff)
            mth = m.node_tree.nodes.new('ShaderNodeMath'); mth.operation = 'GREATER_THAN'; mth.inputs[1].default_value = 0.5
            m.node_tree.links.new(tex.outputs['Alpha'], mth.inputs[0])
            m.node_tree.links.new(mth.outputs[0], bsdf.inputs['Alpha'])
            try:
                m.blend_method = 'CLIP'
            except Exception:
                pass
            try:
                m.surface_render_method = 'DITHERED'
            except Exception:
                pass
            try:
                m.alpha_threshold = 0.5
            except Exception:
                pass
    if emissive_image is not None:
        et = m.node_tree.nodes.new('ShaderNodeTexImage'); et.image = emissive_image
        m.node_tree.links.new(et.outputs['Color'], bsdf.inputs['Emission Color'])
        bsdf.inputs['Emission Strength'].default_value = emit_strength or 1.0
    m.diffuse_color = (*color, 1.0)
    m.use_backface_culling = True
    return m

def load_image(path):
    img = bpy.data.images.load(path); img.pack(); return img

def rgb(hexstr):
    """'#c0673a' → lineaarne RGB (Blender ootab lineaarset; glTF ekspordib sRGB-ks õigesti)."""
    h = hexstr.lstrip('#')
    s = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((c / 12.92) if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in s)

# ---------------------------------------------------------------- armatuur
def make_armature(name, bones):
    """bones: list of dict(name, head=(x,y,z), tail=(x,y,z), parent=None)"""
    arm_data = bpy.data.armatures.new(name + '_arm')
    arm = bpy.data.objects.new(name + '_rig', arm_data)
    bpy.context.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    eb = {}
    for b in bones:
        e = arm_data.edit_bones.new(b['name'])
        e.head = Vector(b['head']); e.tail = Vector(b['tail']); e.roll = 0.0
        if b.get('parent'):
            e.parent = eb[b['parent']]; e.use_connect = False
        eb[b['name']] = e
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in arm.pose.bones:
        pb.rotation_mode = 'QUATERNION'
    return arm

def bind(obj, arm, groups):
    """Seo mesh armatuuriga. groups: {bone: [(vert_index, weight), ...]} (kaalud normaliseeritakse eksportijas)."""
    obj.parent = arm
    mod = obj.modifiers.new('Armature', 'ARMATURE'); mod.object = arm
    for bone, items in groups.items():
        if not items:
            continue
        vg = obj.vertex_groups.new(name=bone)
        for vi, w in items:
            if w > 0.001:
                vg.add([vi], w, 'REPLACE')

def rigid_groups(obj, bone):
    return {bone: [(v.index, 1.0) for v in obj.data.vertices]}

def seg_dist(p, a, b):
    ab = b - a; t = 0.0 if ab.length_squared == 0 else max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (p - (a + ab * t)).length

def soft_groups(obj, bone_specs, radii, max_influences=3):
    """Kaalud kauguse järgi luu lõigust (armatuuri ruumis). radii: {bone: r}; kaal = exp(-(d/r)^2)."""
    segs = {b['name']: (Vector(b['head']), Vector(b['tail'])) for b in bone_specs if b['name'] in radii}
    groups = {k: [] for k in segs}
    mw = obj.matrix_world
    for v in obj.data.vertices:
        p = mw @ v.co
        ws = []
        for name, (a, b) in segs.items():
            d = seg_dist(p, a, b); r = radii[name]
            ws.append((math.exp(-(d / r) ** 2), name))
        ws.sort(reverse=True); ws = ws[:max_influences]
        tot = sum(w for w, _ in ws) or 1.0
        for w, name in ws:
            groups[name].append((v.index, w / tot))
    return groups

# ---------------------------------------------------------------- animatsioonid
def smooth(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def ease_out_back(t):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

def bell(t, a=0.0, b=1.0):
    """0→1→0 vahemikus a..b"""
    if t <= a or t >= b: return 0.0
    return math.sin(math.pi * (t - a) / (b - a))

def action_fcurves(act):
    if hasattr(act, 'fcurves') and not hasattr(act, 'layers'):
        return list(act.fcurves)
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                out.extend(cb.fcurves)
    return out

class Rig:
    """Poseerimine armatuuri (maailma) telgede järgi, sõltumata luu enda telgedest."""
    def __init__(self, arm):
        self.arm = arm
        self.rest = {b.name: b.matrix_local.to_3x3() for b in arm.data.bones}
        self.rest_inv = {k: m.inverted() for k, m in self.rest.items()}
        self.names = [b.name for b in arm.data.bones]

    def clear(self):
        for pb in self.arm.pose.bones:
            pb.location = (0, 0, 0); pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)

    def apply(self, pose):
        """pose: {bone: dict(rot=[(axis,angle),...], loc=(x,y,z), scale=(x,y,z))}; axis = 'X'|'Y'|'Z' (armatuuri telg) või Vector"""
        self.clear()
        for name, p in pose.items():
            if name not in self.rest: continue
            pb = self.arm.pose.bones[name]
            M = self.rest[name]; Mi = self.rest_inv[name]
            R = Matrix.Identity(3)
            for axis, ang in p.get('rot', []):
                ax = {'X': Vector((1, 0, 0)), 'Y': Vector((0, 1, 0)), 'Z': Vector((0, 0, 1))}.get(axis, axis)
                R = R @ Matrix.Rotation(ang, 3, ax)
            pb.rotation_quaternion = (Mi @ R @ M).to_quaternion()
            if 'loc' in p:
                pb.location = Mi @ Vector(p['loc'])
            if 'scale' in p:
                pb.scale = Vector(p['scale'])

    def key_all(self, frame):
        for pb in self.arm.pose.bones:
            pb.keyframe_insert('location', frame=frame)
            pb.keyframe_insert('rotation_quaternion', frame=frame)
            pb.keyframe_insert('scale', frame=frame)

    def make_action(self, name, duration, pose_fn, loop=False):
        arm = self.arm
        act = bpy.data.actions.new(name)
        if not arm.animation_data:
            arm.animation_data_create()
        arm.animation_data.action = act
        if hasattr(act, 'slots'):
            try:
                slot = act.slots.new(id_type='OBJECT', name='rig')
                arm.animation_data.action_slot = slot
            except Exception as e:
                print('slot:', e)
        n = max(2, round(duration * FPS))
        for f in range(n + 1):
            t = f / n
            self.apply(pose_fn(t))
            self.key_all(f)
        # lineaarne interpolatsioon annab eksportijale täpse tulemuse; loop-klippidel algus=lõpp
        for fc in action_fcurves(act):
            for kp in fc.keyframe_points:
                kp.interpolation = 'LINEAR'
        track = arm.animation_data.nla_tracks.new(); track.name = name
        strip = track.strips.new(name, 0, act)
        strip.action_frame_start = 0; strip.action_frame_end = n
        arm.animation_data.action = None
        self.clear()
        return act

# --- standardsed poosid (t 0..1). P = parameetrid: paper (bool), raise (käte tõstmise telg+märk), bounce, lean
def std_poses(P):
    paper = P.get('paper', False)
    swing_axis = 'Y' if paper else 'X'          # jalgade/käte kiik: paberil tasapinnas, 3D-s ette-taha
    arm_raise = P.get('raise', 2.4)              # kui palju käsi üles tõsta (rad)
    bounce = P.get('bounce', 0.10)
    has_weapon = P.get('weapon', False)
    wa = P.get('weapon_arm', 'arm_r'); oa = 'arm_l' if wa == 'arm_r' else 'arm_r'   # löögikäsi ja teine käsi
    ws = -1 if wa == 'arm_l' else 1
    lean = 0.0 if paper else P.get('lean', 0.12)
    def raise_arm(side, amt):                   # side: -1 vasak, +1 parem; tõstab käe küljele-üles (paber) või ette-üles (3D)
        return [('Y', -side * amt)] if paper else [('X', -amt)]

    def idle(t):
        s = math.sin(2 * math.pi * t); s2 = math.sin(2 * math.pi * t + 0.8)
        return {'root': {'loc': (0, 0, 0.03 * s)}, 'spine': {'rot': [('Y', 0.03 * s)], 'scale': (1, 1, 1 + 0.015 * s)},
                'head': {'rot': [('Y', 0.035 * s2)]}, 'arm_l': {'rot': [('Y', 0.06 * s)]}, 'arm_r': {'rot': [('Y', -0.06 * s)]},
                'weapon': {'rot': [('Y', 0.03 * s2)]}}

    def run(t):
        s = math.sin(2 * math.pi * t); a = abs(s)
        return {'root': {'loc': (0, 0, bounce * a), 'rot': [('Y', 0.10 * s), ('X', lean)]},
                'leg_l': {'rot': [(swing_axis, 0.55 * s)]}, 'leg_r': {'rot': [(swing_axis, -0.55 * s)]},
                'arm_l': {'rot': [(swing_axis, -0.45 * s)]}, 'arm_r': {'rot': [(swing_axis, 0.45 * s)]},
                'head': {'rot': [('Y', 0.05 * math.sin(4 * math.pi * t))]}, 'spine': {'rot': [('Y', -0.05 * s)]}}

    def attack(t):
        wind = bell(t, 0.0, 0.42) * 0.25            # tõmme taha
        strike = bell(t, 0.28, 0.75)                # löök
        hop = bell(t, 0.3, 0.7) * 0.12
        if paper:
            return {'root': {'loc': (0, 0, hop), 'rot': [('Y', -0.12 * wind / 0.25 + 0.28 * strike)]},
                    'spine': {'rot': [('Y', -0.15 * wind / 0.25 + 0.35 * strike)]},
                    wa: {'rot': [('Y', ws * (0.9 * wind / 0.25 - 1.5 * strike))]}, oa: {'rot': [('Y', -ws * 0.3 * strike)]},
                    'weapon': {'rot': [('Y', ws * (0.6 * wind / 0.25 - 1.2 * strike))]}, 'head': {'rot': [('Y', 0.15 * strike)]}}
        return {'root': {'loc': (0, -0.28 * strike, hop), 'rot': [('X', -0.15 * wind / 0.25 + 0.22 * strike)]},
                'spine': {'rot': [('X', -0.25 * wind / 0.25 + 0.35 * strike)]},
                wa: {'rot': [('X', -2.2 * wind / 0.25 + 1.4 * strike)]}, oa: {'rot': [('X', 0.4 * strike)]},
                'weapon': {'rot': [('X', -0.9 * wind / 0.25 + 0.9 * strike)]}, 'head': {'rot': [('X', 0.2 * strike)]}}

    def sup(t):
        jump = 0.7 * math.sin(math.pi * t) if 0 < t < 1 else 0.0
        spin = 2 * math.pi * smooth((t - 0.12) / 0.7)
        up = bell(t, 0.05, 0.95)
        return {'root': {'loc': (0, 0, jump), 'rot': [('Z', spin)]},
                'arm_l': {'rot': raise_arm(-1, arm_raise * up)}, 'arm_r': {'rot': raise_arm(1, arm_raise * up)},
                'weapon': {'rot': [('Y', 0.8 * up)]}, 'spine': {'rot': [('Y', 0.1 * math.sin(4 * math.pi * t))]},
                'leg_l': {'rot': [(swing_axis, 0.4 * up)]}, 'leg_r': {'rot': [(swing_axis, -0.4 * up)]}}

    def hit(t):
        b = bell(t); shake = math.sin(2 * math.pi * 2.5 * t) * (1 - t) * 0.12
        if paper:
            return {'root': {'rot': [('Y', shake)], 'scale': (1 + 0.12 * b, 1, 1 - 0.12 * b)},
                    'spine': {'rot': [('Y', -0.2 * b)]}, 'head': {'rot': [('Y', 0.25 * b)]},
                    'arm_l': {'rot': [('Y', -0.5 * b)]}, 'arm_r': {'rot': [('Y', 0.5 * b)]}}
        return {'root': {'loc': (0, 0.18 * b, 0), 'rot': [('Y', shake)], 'scale': (1 + 0.08 * b, 1 + 0.08 * b, 1 - 0.1 * b)},
                'spine': {'rot': [('X', -0.3 * b)]}, 'head': {'rot': [('X', -0.35 * b)]},
                'arm_l': {'rot': [('X', -0.6 * b)]}, 'arm_r': {'rot': [('X', -0.6 * b)]}}

    def death(t):
        f = smooth(t / 0.55); bounce_ = bell(t, 0.55, 0.85) * 0.06
        if paper:
            return {'root': {'rot': [('Y', 0.5 * math.pi * f)], 'loc': (0.1 * f, 0, bounce_)},
                    'arm_l': {'rot': [('Y', -1.2 * f)]}, 'arm_r': {'rot': [('Y', 1.0 * f)]}, 'head': {'rot': [('Y', 0.3 * f)]},
                    'weapon': {'rot': [('Y', 0.9 * f)]}}
        return {'root': {'rot': [('X', -0.5 * math.pi * f)], 'loc': (0, 0.1 * f, bounce_)},
                'arm_l': {'rot': [('X', -1.5 * f)]}, 'arm_r': {'rot': [('X', -1.5 * f)]}, 'head': {'rot': [('X', -0.3 * f)]},
                'leg_l': {'rot': [('X', 0.3 * f)]}, 'leg_r': {'rot': [('X', -0.3 * f)]}}

    def win(t):
        a = abs(math.sin(2 * math.pi * t)); s = math.sin(2 * math.pi * t)
        up = smooth(t / 0.25)
        return {'root': {'loc': (0, 0, 0.35 * a), 'rot': [('Y', 0.08 * s)]},
                'arm_l': {'rot': raise_arm(-1, arm_raise * up + 0.2 * s)}, 'arm_r': {'rot': raise_arm(1, arm_raise * up - 0.2 * s)},
                'head': {'rot': [('Y', -0.15 * s)]}, 'spine': {'rot': [('Y', 0.1 * s)]}, 'weapon': {'rot': [('Y', 0.5 * up)]},
                'leg_l': {'rot': [(swing_axis, 0.3 * a)]}, 'leg_r': {'rot': [(swing_axis, 0.3 * a)]}}

    def dance(t):
        s = math.sin(2 * math.pi * t); a = abs(s)
        return {'root': {'loc': (0.18 * s, 0, 0.06 * a), 'rot': [('Y', 0.18 * s)]},
                'arm_l': {'rot': raise_arm(-1, arm_raise * (0.5 + 0.5 * s))}, 'arm_r': {'rot': raise_arm(1, arm_raise * (0.5 - 0.5 * s))},
                'head': {'rot': [('Y', -0.25 * s)]}, 'spine': {'rot': [('Y', -0.1 * s)]}, 'weapon': {'rot': [('Y', 0.4 * s)]},
                'leg_l': {'rot': [(swing_axis, 0.25 * s)]}, 'leg_r': {'rot': [(swing_axis, -0.25 * s)]}}

    def spawn(t):
        s = max(0.01, ease_out_back(t)); spin = 2 * math.pi * smooth(t / 0.8)
        return {'root': {'scale': (s, s, s), 'rot': [('Z', spin)]}}

    return {'Idle': (2.0, idle, True), 'Run': (0.6, run, True), 'Attack': (0.45, attack, False), 'Super': (0.8, sup, False),
            'Hit': (0.3, hit, False), 'Death': (1.0, death, False), 'Win': (1.2, win, False), 'Dance': (1.0, dance, True),
            'Spawn': (0.5, spawn, False)}

def build_animations(arm, P, extra=None):
    rig = Rig(arm)
    poses = std_poses(P)
    if extra: poses.update(extra)
    for name, (dur, fn, loop) in poses.items():
        rig.make_action(name, dur, fn, loop)
    return rig

# ---------------------------------------------------------------- eksport
def export_glb(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.object.select_all(action='SELECT')
    kw = dict(filepath=path, export_format='GLB', export_animations=True, export_animation_mode='ACTIONS',
              export_apply=True, export_yup=True, export_skins=True, export_morph=False,
              export_optimize_animation_size=True, export_force_sampling=True, export_image_format='AUTO', export_vertex_color='ACTIVE')
    try:
        bpy.ops.export_scene.gltf(**kw)
    except TypeError:
        for k in ('export_optimize_animation_size', 'export_image_format', 'export_vertex_color'):
            kw.pop(k, None)
        bpy.ops.export_scene.gltf(**kw)
    print('GLB:', path, round(os.path.getsize(path) / 1024), 'kB')

def save_blend(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=path)
