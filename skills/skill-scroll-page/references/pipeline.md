# Pipeline: commands, numbers, recipes

Everything runs from the project root. `WORK=work`, `ASSETS=site/assets`.

## 1. Render

```bash
# motion check (EEVEE, 25% res)
blender -b -P world/world.py -- --out work --quality preview
# look-dev (EEVEE, full res)
blender -b -P world/world.py -- --out work --quality draft
# final (Cycles, Metal GPU, 256 spp, denoise), detached
nohup blender -b -P world/world.py -- --out work --quality final > work/render.log 2>&1 &
echo $! > work/render.pid
# mobile chain: same flight, portrait frame
blender -b -P world/world.py -- --out work --quality draft --aspect 9:16
# only some segments
blender -b -P world/world.py -- --out work --quality final --only dive_1,conn_0
# write world.blend only (open it in the Blender UI to tweak by hand)
blender -b -P world/world.py -- --out work --save-only
```

Outputs:
- `work/frames/<16x9|9x16>/<segment>/####.png`
- `work/posters/<aspect>/<scene>.webp`
- `work/segments.txt` (name, start frame, end frame, kind, scene id)
- `work/world.blend`

Check progress with `tail -f work/render.log | grep scroll-page`. Stop a render with
`kill $(cat work/render.pid)`, then `pgrep -fl Blender` to confirm it's gone.

### Measured timings (Apple M4, Blender 5.3, template's placeholder world)

| Quality | Aspect | Frames | Time |
|---|---|---|---|
| preview | 16:9 (480×270) | 157 (dive + conn) | 11 s including startup |
| preview | 16:9 + 9:16 | 409 each | 96 s total |

Draft and final depend heavily on the scene. Always calibrate with `--only dive_0` and
extrapolate before promising a time.

## 2. Contact sheet (review before encoding)

```bash
cd work/frames/16x9
ffmpeg -v error -y -i dive_0/0001.png -i dive_0/0049.png -i dive_0/0097.png -i conn_0/0127.png \
  -filter_complex "[0][1][2][3]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0" ../../sheet.png
```

Seam identity check (it should print `max 0`):

```bash
python3 -c "from PIL import Image,ImageChops as C;a=Image.open('dive_0/0097.png').convert('RGB');b=Image.open('conn_0/0097.png').convert('RGB');print('max',max(x[1] for x in C.difference(a,b).getextrema()))"
```

## 3. Encode

```bash
bash references/encode.sh work site/assets   # FPS=30 bash … if you changed FPS
```

| Variant | Scale | crf | GOP | Why |
|---|---|---|---|---|
| desktop `name.mp4` | native | 20 | 8 | sharp, scrubs fine from a blob |
| mobile `name-m.mp4` | 720 wide | 23 | 4 | phone decoders pay per frame-from-keyframe |

If phones still stutter, use `-g 2` (or `-g 1`, all-intra). If the files are too heavy, raise
crf to 24–26. Don't go above crf 20 on desktop: video is already softer than the render.

## 4. Camera recipes

The template's `build_camera()` writes keyframes `(frame, eye, target)` for the camera and a
Track-To target empty. All keys use bezier interpolation with `AUTO` handles. Swap the key
generation for one of these:

- **Fly-through (the default):** per scene, a start pose (far and high) → a mid pose (lerp, lifted slightly) → an end pose (close and low, orbiting `orbit_deg`). Per connector, an apex above the midpoint (`hop_height`) → the next scene's start pose. The camera reverses direction at each seam (pull up, hop over). That reads as intentional in a miniature or map-like world and as a stutter in a grounded first-person world.
- **Walkthrough:** one forward path, no apex and no pull-back.
  - Put the keys along a spline that passes *through* each scene: doorway → room → next doorway. Each dive is the part inside the scene; each connector is the corridor or street between scenes.
  - Keep the target always ahead of the eye: target = eye + tangent × 5.
  - The mid-leg move can be expressive (half-orbit, crane-up, lateral track), as long as the camera is drifting forward at both ends of every segment.
- **Locked isometric glide:**
  - Delete the Track-To constraint and set a fixed rotation, for example (54.7°, 0, 45°).
  - Optionally use `cam_data.type='ORTHO'` with `ortho_scale` around 12.
  - Only `location` is keyed, moving along the line of scenes at a constant height.
  - Calmest and cheapest to re-render.
- **Turntable inside a dive:** keyframe the scene root's `rotation_euler.z` from 0 to a target value over `[dive_start, dive_end]`. Use linear interpolation if the rotation should continue across seams, or bezier so it settles.

Pacing per scene (dwell, linger) belongs in the engine config, not in uneven keyframe spacing.
Keep the clip motion expressive and the scroll mapping restrained.

## 5. Look-dev notes

- **Colour management:** use the AgX view transform (set by the template). Brand hexes are converted sRGB → linear in `hex_rgba()`.
- **Lighting:** sun (soft angle about 8°) plus a large area fill is the neutral studio default. For architectural photoreal, use an HDRI through `SW_HDRI=/path/sky.exr` with final quality.
- **Background:** `BG` should equal the page's `--sw-bg`, so posters and clips sit seamlessly on the page.
- **Floating scenes over a gradient:** set `sc.render.film_transparent = True`, render RGBA PNG, and composite in ffmpeg. Simpler: match the world background to the page.
- **Text and logos inside the world:** use real text objects (`bpy.ops.object.text_add`) with the brand font file. They stay crisp and correct, which AI video never manages.

## 6. Blender 5.x API notes

- `Material.use_nodes` and `World.use_nodes` warn about deprecation (removal in 6.0) but still work on 5.3.
- Use `bpy.ops.wm.read_factory_settings(use_empty=True)` for a clean scene each run, so builds are reproducible.
- Principled BSDF input names: `Transmission Weight` and `Emission Color` (4.x+). The template tries both the old and new names.
- Cycles on Metal:
  ```python
  prefs = bpy.context.preferences.addons['cycles'].preferences
  prefs.compute_device_type = 'METAL'
  prefs.get_devices()
  scene.cycles.device = 'GPU'
  ```
