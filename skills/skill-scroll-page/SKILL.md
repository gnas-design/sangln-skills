---
name: skill-scroll-page
description: >
  Build an immersive scroll-scrubbed "fly through the world" landing page with
  Blender. As the visitor scrolls, a pre-rendered camera flies from outside each
  scene into it, then flows on to the next scene with no cuts — one continuous
  flight through one 3D world. Interviews the user for the topic, story beats and
  brand kit, builds the world and the camera path in Blender headless (Python),
  renders preview → draft → final, encodes scrub-ready clips with ffmpeg and wires
  a portable, framework-agnostic scroll-scrub engine. Use for a "3D world" /
  "browse-through-the-industry" hero, a scroll cinematic, a product or property
  fly-through, a diorama landing, or any page where scroll should drive a camera.
allowed-tools: Bash, Read, Write, Edit, AskUserQuestion, Skill
---

# skill-scroll-page (Blender)

**Scroll drives a camera.** The page scrubs pre-rendered video by scroll position (the
Apple product-page technique). The footage comes from **one Blender scene with one
camera on one animated path**; each section's *dive* and each *connector* is a frame
range of that single animation.

Because every clip is a slice of the same continuous take, the hard problem of AI-video
pipelines disappears: **seams are frame-identical by construction**. The last frame of
one range *is* the first frame of the next. Camera velocity is continuous too, because
it is one bezier curve. Verified: the boundary frame rendered from both neighbouring
ranges is pixel-identical (max diff 0).

Files in `references/`:

| File | What it is |
|---|---|
| `world_template.py` | Blender script. It builds the world, places scenes, animates the camera, sets up render quality and renders each segment into its own frame folder plus a poster per scene. Edit three marked blocks. |
| `encode.sh` | ffmpeg: turns frame folders into scrub-ready mp4 (desktop and mobile) and copies the posters. |
| `scrub-engine.js` | The portable vanilla-JS scrub engine. It builds its own DOM and CSS, loads clips as blobs, crossfades seams, shows pinned copy and a route rail, handles reduced motion and is hardened for phones. |
| `index-template.html` | A minimal standalone page that mounts the engine. |
| `pipeline.md` | Step-by-step commands, timing numbers, camera recipes and Blender 5 API notes. |
| `shot-design.md` | Intake checklist, camera grammar per industry, copy structure. |

Do not assume a frontend framework. The engine drops into plain HTML, Next.js, Vue or a
server-rendered page.

---

## Step 0 — Bootstrap

1. **Blender**: run `blender --version` (or `/Applications/Blender.app/Contents/MacOS/Blender`). The template targets Blender 4.2+ and is tested on 5.3. If Blender is missing, ask the user to install it from blender.org. Do not download installers yourself.
2. **ffmpeg** must be on `$PATH`, with libx264.
3. **Machine budget**: check RAM and chip (`sysctl hw.memsize machdep.cpu.brand_string`). On a 16 GB laptop, run **one Blender process at a time**.
4. **Background process hygiene**:
   - Run long renders detached and record the PID.
   - When a render finishes or fails, confirm nothing is left (`pgrep -fl Blender`).
   - Stop any preview HTTP server and headless browser you started before ending the turn.

## Step 1 — Interview

Ask openly for the **subject**: "What should this world be about?" Their words, not a
made-up multiple choice.

Use structured choices only for things that can be enumerated:

1. **Subject and brand.** The pitch, display name, and 4–6 hex colours. Pick one as the background and one as the accent.
2. **Look** (Blender shading direction): studio product render, architectural photoreal, stylised low-poly diorama, or night/neon. This sets materials, lighting and engine.
3. **Camera style.** Always ask, by feel, and record it as `CAMERA`.
   - **Fly-through:** dive into each scene, hop over to the next. This is what the template ships.
   - **Walkthrough:** one forward glide that never pulls back. Best for photoreal.
   - **Locked isometric glide:** fixed angle, the world slides past. Calmest.
   - Give each a one-line trade-off (see `shot-design.md`).
4. **Sections.** 3–7 ordered scenes, each with what is *in* it plus eyebrow, title, one body line and 0–3 tags. The last one is the hero plus the call to action.
5. **Mobile.** Always ask. "Mobile version = a second render with a vertical 9:16 camera, about 2× render time." Yes means rendering `--aspect 9:16` and wiring `clipMobile`, `connectorsMobile` and `stillMobile`. No means desktop only. The engine still degrades gracefully on phones.
6. **Assets.** Where the geometry comes from:
   - Procedural in Python: the default, zero downloads.
   - The user's own `.blend` or `.glb` files.
   - Free CC0 libraries such as Poly Haven (HDRIs, textures, models). Ask before downloading anything, and say what and how big.

   Never ship assets whose licence you haven't checked.

Then state the render plan with **measured** time, not guesses (Step 4 calibrates):
frames = N×dive + (N−1)×conn, multiplied by seconds per frame at each quality.

## Step 2 — Build the world

Copy `references/world_template.py` into the project, for example `world/world.py`, and edit
its three blocks:

- **`SCENES`**: id, world position `at` (space the scenes about 12–20 m apart so connectors have room), accent colour, and `focus` (where the dive ends up looking).
- **`build_scene(i, s)`**: model each scene around its origin. Procedural boxes, bevels and booleans; or append from a `.blend` with `bpy.data.libraries.load`; or `bpy.ops.import_scene.gltf`. For a turntable, keyframe `root.rotation_euler.z` across the dive's frame range.
- **`CAMERA`**: frames per dive and connector, start and end distances and heights, hop apex, lens, orbit swing. The flight keys are generated from these. For walkthrough or locked-iso camera recipes, see `pipeline.md` → Camera recipes.

Global look lives in `build_world()` (background colour, sun and fill light, optional HDRI
via the `SW_HDRI` env var) and in `material()`.

Keep every scene in the **same world file**, lit by the same lights. That is what makes
the world cohesive. There is no per-scene style drift to manage.

## Step 3 — Preview the motion (minutes)

```bash
blender -b -P world/world.py -- --out work --quality preview            # 25% res, EEVEE
```

Make a contact sheet of a few frames per segment (ffmpeg `xstack`, see `pipeline.md`) and
look at it before going further:

- Composition: subject in frame and centred.
- The dive end does not clip into geometry.
- The connector apex is not too high or too low.
- Nothing pops at the seams.

Tune `CAMERA` and re-run. A full 3-scene preview takes about 45 s on an M4.

Encode the preview and wire it into the page (Steps 6–7) so the user can **scroll it for
real** before any expensive render. Show it and get a go.

## Step 4 — Draft and final renders

- `--quality draft`: EEVEE at full resolution, for look-dev of materials and light.
- `--quality final`: Cycles on the GPU (Metal on Apple silicon), 256 samples with denoising and a fixed seed. Run overnight.

**Calibrate first.** Render one segment with `--only dive_0`. Time it and extrapolate to all
segments and both aspects. Tell the user the estimate, and run the rest detached:

```bash
nohup blender -b -P world/world.py -- --out work --quality final > work/render.log 2>&1 &
echo $! > work/render.pid
```

Re-render only what changed with `--only dive_1,conn_0`. **Seam law:** a change that
affects the camera or anything visible at a boundary frame means re-rendering *both*
segments that share that boundary, at the same quality. Never mix preview, draft and final
clips in one build: the look shifts at the seam.

## Step 5 — Mobile (only if opted in)

Run the same command with `--aspect 9:16`. The camera path is identical; only the frame
changes. Check the composition in portrait, since a subject centred at 16:9 may need the
`focus` nudged. Posters come out as `posters/9x16/<scene>.webp`.

## Step 6 — Encode

```bash
bash references/encode.sh work site/assets
```

Desktop clips are native resolution, crf 20, GOP 8, with faststart and no audio. Mobile clips
are 720 wide, crf 23, GOP 4. Posters are copied as `<scene>.webp` and `<scene>-m.webp`.

Scrubbing works through **blob URLs** (the engine fetches each clip whole), so you don't need
all-intra encoding or byte-range support on the host.

## Step 7 — Assemble the page

Copy `scrub-engine.js` (and `index-template.html` if the page is standalone). One section per
scene: `clip = vid/dive_i.mp4` and `still = <scene>.webp`. Connectors are
`vid/conn_i.mp4` (length N−1). Mobile uses the `-m` variants.

Pacing knobs:
- `diveScroll` and `connScroll`: global scroll length per clip type.
- Per-section `scroll`: longer dwell in that scene.
- `linger` (0–0.6): the camera settles mid-scene while the copy peaks.

Theme with `--sw-bg` (set it to the world background), `--sw-ink` and `--sw-accent`. See the
header of `scrub-engine.js` for the full config.

## Step 8 — QA

- Serve locally, scroll in a real browser, and check each seam both forward and backward.
- Confirm `video.seekable.end(0) > 0` and that `currentTime` tracks the scroll.
- Check the console for errors.
- For a mobile build, emulate a phone with the CPU throttled 4–6× and scroll fast. Confirm the `-m.mp4` files are served and are portrait (`videoWidth < videoHeight`).
- Check reduced motion: it should show stills only.
- Shut down the server and browser afterwards.

Note: headless Chrome with `--disable-gpu` often won't paint `<video>`, so a blank screenshot
there is not a bug. Verify with a real or GPU-enabled browser, or read the video state through JS.

## Gotchas

- **Blender 5 layered actions.** `action.fcurves` is gone; fcurves live in `action.layers[].strips[].channelbags[].fcurves`. The template handles both.
- **EEVEE engine id.** It is `BLENDER_EEVEE_NEXT` on 4.2–4.x and `BLENDER_EEVEE` on 5.x. The template detects which.
- **Glass looks opaque in preview.** EEVEE preview turns raytracing off. Expect real refraction only in draft or final.
- **Frame numbering.** Blender names frames by absolute number (`0097.png`). `encode.sh` passes `-start_number`.
- **Run shell loops in bash, not zsh.** zsh arrays are 1-indexed. `encode.sh` is bash.
- **Camera eases to a stop at every seam.** Handles were set to `AUTO_CLAMPED` or `VECTOR`. Keep `AUTO` on all flight keys so velocity flows through.
- **Seam pop after an edit.** Only one side of a boundary was re-rendered, or the two sides came from different quality levels or seeds. Re-render both neighbours.
- **Out of memory on 16 GB.** Lower Cycles samples or use `--quality draft`. Never run two Blenders at once.
- **The engine's iOS behaviour.** Keep the `playsinline` and `muted` attributes and the poster-until-paint behaviour if you port the engine into a framework.
