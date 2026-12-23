"""skill-scroll-page — Blender world template (build + camera flight + render).

One .blend world, every scene placed in space, ONE camera on ONE continuous animated
path. Each section's "dive" and each "connector" is just a frame range of that same
animation, so every seam is frame-identical by construction (the last frame of one
range IS the first frame of the next) and camera velocity never jumps.

Run headless (all flags after `--` belong to this script):

  blender -b -P world_template.py -- --out WORK --quality draft --aspect 16:9
  blender -b -P world_template.py -- --out WORK --quality final --aspect 9:16 --only dive_0,conn_0
  blender -b -P world_template.py -- --out WORK --quality preview --save-only   # just write world.blend

Qualities:  preview = EEVEE 25% res, few samples (motion check in minutes)
            draft   = EEVEE full res (look-dev)
            final   = Cycles on Metal GPU, denoised (overnight)
Output:     WORK/frames/<aspect>/<segment>/####.png   (one folder per clip)
            WORK/posters/<aspect>/<scene>.webp         (frame 0 of each dive = poster)
            WORK/world.blend
Then encode with encode.sh.

Edit the three marked blocks: SCENES (what is in each place), build_scene() (how to
model it — the placeholder makes a plinth + simple building so the template renders
something), and the camera numbers in CAMERA. Everything else is plumbing.
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector

# ───────────────────────────── 1. SCENES (edit) ──────────────────────────────
# One entry per section, in scroll order. `at` = world position of the scene centre
# (metres). Space scenes far enough apart that the connector has room to travel.
# `focus` = where the dive ends up looking (offset from `at`).
SCENES = [
    dict(id='scene_a', at=(0, 0, 0),   color='#065F46', focus=(0, 0, 1.2)),
    dict(id='scene_b', at=(14, 6, 0),  color='#B45309', focus=(0, 0, 1.6)),
    dict(id='scene_c', at=(28, 0, 0),  color='#1D4ED8', focus=(0, 0, 1.0)),
]
BG = '#F5F5F4'           # page/world background colour (match --sw-bg)
PALETTE = {}             # optional named hexes for build_scene()

# ───────────────────────────── 2. CAMERA (edit) ──────────────────────────────
FPS = 24
CAMERA = dict(
    dive_frames=96,        # frames per dive  (96 @24fps = 4 s of footage)
    conn_frames=60,        # frames per connector
    start_dist=13.0,       # dive start: distance back from the scene
    start_height=8.0,      #             and height above it  (establishing view)
    end_dist=6.0,          # dive end:   close-in distance (keep the subject in frame)
    end_height=2.6,        #             and height
    hop_height=9.0,        # connector apex height (aerial hop between scenes)
    lens=35,               # mm; 28–35 reads architectural, 50+ reads product
    orbit_deg=25,          # how far the camera swings around each scene during the dive
)
SEED = 7                 # fixed seed = re-renders are pixel-identical

# ───────────────────────────── helpers ───────────────────────────────────────

def hex_rgba(h, a=1.0):
    h = h.lstrip('#')
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    return (*lin, a)


def material(name, color, rough=0.5, metal=0.0, emit=None, glass=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value = hex_rgba(color)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    if glass:
        for key in ('Transmission Weight', 'Transmission'):
            if key in p.inputs:
                p.inputs[key].default_value = 1.0
                break
        p.inputs['Roughness'].default_value = 0.05
    if emit:
        for key in ('Emission Color', 'Emission'):
            if key in p.inputs:
                p.inputs[key].default_value = hex_rgba(emit)
                break
        if 'Emission Strength' in p.inputs:
            p.inputs['Emission Strength'].default_value = 3.0
    return m


def box(name, loc, size, mat, bevel=0.03, parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new('bevel', 'BEVEL')
        mod.width = bevel
        mod.segments = 3
    o.data.materials.append(mat)
    for poly in o.data.polygons:
        poly.use_smooth = True
    if parent:
        o.parent = parent
    return o


def empty(name, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    o.location = loc
    bpy.context.scene.collection.objects.link(o)
    return o


# ───────────────────────────── 3. build_scene (edit) ─────────────────────────

def build_scene(i, s):
    """Model scene `s` around its origin. Replace the placeholder with the real thing:
    procedural geometry here, or append assets from a .blend you own:
        with bpy.data.libraries.load('/path/assets.blend', link=False) as (src, dst):
            dst.objects = ['Villa']
        for o in dst.objects: bpy.context.scene.collection.objects.link(o)
    Use a turntable by keyframing root.rotation_euler.z over the dive's frame range.
    """
    root = empty(s['id'], s['at'])
    base = material(f"{s['id']}_plinth", '#E7E5E4', rough=0.8)
    body = material(f"{s['id']}_body", s['color'], rough=0.45)
    glass = material(f"{s['id']}_glass", '#BFDBFE', glass=True)
    warm = material(f"{s['id']}_light", '#FFF7ED', emit='#FDE68A')

    box('plinth', (0, 0, 0.15), (5, 5, 0.3), base, bevel=0.08, parent=root)
    floors = 3 + i
    for f in range(floors):
        z = 0.3 + f * 0.9
        box(f'slab{f}', (0, 0, z + 0.05), (3.2, 2.6, 0.1), body, parent=root)
        box(f'glass{f}', (0, 0, z + 0.45), (3.0, 2.4, 0.7), glass, bevel=0.0, parent=root)
        box(f'core{f}', (0, 0, z + 0.45), (1.0, 1.0, 0.7), warm, bevel=0.0, parent=root)
    box('roof', (0, 0, 0.3 + floors * 0.9 + 0.05), (3.4, 2.8, 0.12), body, parent=root)
    return root


# ───────────────────────────── world + light ─────────────────────────────────

def build_world():
    sc = bpy.context.scene
    w = bpy.data.worlds.new('World')
    sc.world = w
    w.use_nodes = True
    bgn = w.node_tree.nodes['Background']
    bgn.inputs['Color'].default_value = hex_rgba(BG)
    bgn.inputs['Strength'].default_value = 0.6
    hdri = os.environ.get('SW_HDRI')          # optional: path to an .hdr/.exr you own
    if hdri and os.path.exists(hdri):
        env = w.node_tree.nodes.new('ShaderNodeTexEnvironment')
        env.image = bpy.data.images.load(hdri)
        w.node_tree.links.new(env.outputs['Color'], bgn.inputs['Color'])
        bgn.inputs['Strength'].default_value = 1.0

    bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0))
    ground = bpy.context.active_object
    ground.name = 'ground'
    ground.data.materials.append(material('ground', BG, rough=0.9))

    bpy.ops.object.light_add(type='SUN', location=(0, 0, 30))
    sun = bpy.context.active_object
    sun.data.energy = 3.0
    sun.data.angle = math.radians(8)          # soft shadows
    sun.rotation_euler = (math.radians(50), 0, math.radians(35))

    bpy.ops.object.light_add(type='AREA', location=(-10, -12, 14))
    fill = bpy.context.active_object
    fill.data.energy = 2500
    fill.data.size = 12
    fill.rotation_euler = (math.radians(55), 0, math.radians(-40))


# ───────────────────────────── camera flight ─────────────────────────────────

def pose(s, dist, height, yaw_deg, look_z):
    c = Vector(s['at'])
    yaw = math.radians(yaw_deg)
    eye = c + Vector((math.sin(yaw) * dist, -math.cos(yaw) * dist, height))
    tgt = c + Vector((s['focus'][0], s['focus'][1], look_z))
    return eye, tgt


def build_camera():
    """Keyframes: dive_i = [k, k+dive_frames], conn_i = [end of dive_i, start of dive_i+1].
    AUTO bezier handles on one curve => position AND velocity continuous at every seam."""
    sc = bpy.context.scene
    cam_data = bpy.data.cameras.new('cam')
    cam_data.lens = CAMERA['lens']
    cam_data.clip_end = 1000
    cam = bpy.data.objects.new('cam', cam_data)
    sc.collection.objects.link(cam)
    sc.camera = cam
    target = empty('cam_target')
    con = cam.constraints.new('TRACK_TO')
    con.target = target
    con.track_axis = 'TRACK_NEGATIVE_Z'
    con.up_axis = 'UP_Y'

    keys = []          # (frame, eye, target)
    segments = []      # (name, start, end, kind, scene_index)
    f = 1
    D, C = CAMERA['dive_frames'], CAMERA['conn_frames']
    for i, s in enumerate(SCENES):
        yaw0 = -CAMERA['orbit_deg'] / 2
        e0, t0 = pose(s, CAMERA['start_dist'], CAMERA['start_height'], yaw0, 0.6)
        e1, t1 = pose(s, CAMERA['end_dist'], CAMERA['end_height'], yaw0 + CAMERA['orbit_deg'], s['focus'][2])
        if i == 0:
            keys.append((f, e0, t0))
        mid_e = e0.lerp(e1, 0.5) + Vector((0, 0, 0.6))
        keys.append((f + D // 2, mid_e, t0.lerp(t1, 0.5)))
        keys.append((f + D, e1, t1))
        segments.append((f'dive_{i}', f, f + D, 'dive', i))
        f += D
        if i < len(SCENES) - 1:
            n = SCENES[i + 1]
            ne0, nt0 = pose(n, CAMERA['start_dist'], CAMERA['start_height'], -CAMERA['orbit_deg'] / 2, 0.6)
            apex = (e1 + ne0) / 2 + Vector((0, 0, CAMERA['hop_height']))
            keys.append((f + C // 2, apex, (t1 + nt0) / 2))
            keys.append((f + C, ne0, nt0))
            segments.append((f'conn_{i}', f, f + C, 'conn', i))
            f += C

    for frame, eye, tgt in keys:
        cam.location = eye
        cam.keyframe_insert('location', frame=frame)
        target.location = tgt
        target.keyframe_insert('location', frame=frame)
    for ob in (cam, target):
        ad = ob.animation_data
        fcurves = getattr(ad.action, 'fcurves', None)
        if fcurves is None:   # Blender 5 layered actions
            fcurves = [fc for layer in ad.action.layers for strip in layer.strips
                       for bag in strip.channelbags for fc in bag.fcurves]
        for fc in fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = 'BEZIER'
                kp.handle_left_type = kp.handle_right_type = 'AUTO'
    sc.frame_start, sc.frame_end = 1, f
    return cam, segments


# ───────────────────────────── render setup ──────────────────────────────────

def setup_render(quality, aspect):
    sc = bpy.context.scene
    sc.render.fps = FPS
    w, h = (1920, 1080) if aspect == '16:9' else (1080, 1920)
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 25 if quality == 'preview' else 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    try:
        sc.view_settings.view_transform = 'AgX'
    except TypeError:
        pass
    engines = {e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items}
    if quality == 'final':
        sc.render.engine = 'CYCLES'
        sc.cycles.samples = 256
        sc.cycles.use_denoising = True
        sc.cycles.seed = SEED
        try:
            prefs = bpy.context.preferences.addons['cycles'].preferences
            prefs.compute_device_type = 'METAL'
            prefs.get_devices()
            for d in prefs.devices:
                d.use = True
            sc.cycles.device = 'GPU'
        except Exception as e:  # CPU fallback still works
            print('GPU setup failed, using CPU:', e)
    else:
        sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in engines else 'BLENDER_EEVEE'
        ee = sc.eevee
        ee.taa_render_samples = 16 if quality == 'preview' else 64
        for attr in ('use_raytracing', 'use_shadows'):
            if hasattr(ee, attr):
                setattr(ee, attr, quality != 'preview')


def render_segments(segments, out, aspect, only):
    sc = bpy.context.scene
    tag = aspect.replace(':', 'x')
    for name, a, b, kind, i in segments:
        if only and name not in only:
            continue
        sc.frame_start, sc.frame_end = a, b
        sc.render.filepath = os.path.join(out, 'frames', tag, name, '')
        print(f'[scroll-page] render {name} frames {a}-{b}', flush=True)
        bpy.ops.render.render(animation=True)
        if kind == 'dive':                     # poster = first frame of the dive
            sc.frame_set(a)
            sc.render.image_settings.file_format = 'WEBP'
            sc.render.image_settings.quality = 86
            sc.render.filepath = os.path.join(out, 'posters', tag, SCENES[i]['id'] + '.webp')
            bpy.ops.render.render(write_still=True)
            sc.render.image_settings.file_format = 'PNG'


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='work')
    ap.add_argument('--quality', choices=['preview', 'draft', 'final'], default='preview')
    ap.add_argument('--aspect', choices=['16:9', '9:16'], default='16:9')
    ap.add_argument('--only', default='', help='comma list of segment names')
    ap.add_argument('--save-only', action='store_true')
    a = ap.parse_args(argv)
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    build_world()
    for i, s in enumerate(SCENES):
        build_scene(i, s)
    _, segments = build_camera()
    setup_render(a.quality, a.aspect)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'world.blend'))
    with open(os.path.join(out, 'segments.txt'), 'w') as fh:
        for name, st, en, kind, i in segments:
            fh.write(f'{name} {st} {en} {kind} {SCENES[i]["id"]}\n')
    print('[scroll-page] segments:', [(n, s, e) for n, s, e, *_ in segments], flush=True)
    if not a.save_only:
        render_segments(segments, out, a.aspect, set(filter(None, a.only.split(','))))
    print('[scroll-page] done', flush=True)


main()
