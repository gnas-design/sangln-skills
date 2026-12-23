# Shot design: intake, camera grammar, copy

## Intake checklist

Write these down before touching Blender:

- `SUBJECT`: the business plus a one-line pitch, in the user's own words.
- `BRAND_NAME`, `PALETTE` (4–6 named hexes), `BG` (usually the lightest, and it becomes `--sw-bg`), `ACCENT`.
- `LOOK`: one of these.
  - **Studio product:** neutral background, soft area lights, glossy or matte hero materials.
  - **Architectural photoreal:** HDRI sky, real materials (concrete, glass, wood), 28–35 mm lens, no people.
  - **Stylised diorama:** low-poly, bevelled, island plinths, tilt-shift depth of field.
  - **Night / neon:** dark background, emissive windows and signs, rim light.
- `CAMERA`: fly-through, walkthrough or locked-iso. Always asked; trade-offs below.
- `SECTIONS[]`: `id`, `label`, what is in the scene (props that signal this stage), `eyebrow`, `title`, `body` (one sentence), `tags[]` (0–3). The last section is the hero plus `cta`.
- `MOBILE`: yes or no. Always asked. Yes means a 9:16 render as well, about 2× render time.
- `ASSETS`: procedural, the user's files, or a CC0 library. Ask before any download.

## Camera style trade-offs (say one line each to the user)

| Style | Feels like | Trade-off |
|---|---|---|
| Fly-through | Zoom out to the map, hop to the next island | Reverses direction at each seam: charming in miniature, jarring in realism |
| Walkthrough | One steadicam take through the whole story | Needs scenes laid out as a connected path (doors, streets) |
| Locked-iso | Calm, fixed angle, the world slides past | Least drama, fastest to iterate |

## Camera grammar by concept (mid-dive move)

| Concept | Move |
|---|---|
| Product / luxury | slow half-orbit around the hero object, then continue past it |
| Real estate / hospitality | steadicam glide through doorways; gentle crane-up in atria |
| Industrial / logistics | low lateral track along the line, foreground parallax |
| Travel / outdoors | drone-style rise-and-reveal, then a descending swoop |
| Food / craft | push in close to the craft moment, ease back, carry on |
| Playful miniature | dives plus aerial hops (the template default) |

Rules:
- Inside one segment the camera is free.
- Across a seam, never reverse velocity unless the style is fly-through.
- One curve with `AUTO` handles keeps velocity continuous automatically.

## Composition

- Every clip is shown with `object-fit: cover`. Keep the focal subject centred with headroom, and nothing essential at the far left or right edges.
- For the mobile chain, check the 9:16 frames separately. Nudge `focus` or the lens per scene if needed; the path stays the same.
- Leave calm negative space where the pinned copy sits (lower-left by default in the engine).

## Copy structure (per section)

- **Eyebrow:** 2–5 words, the stage name or value label.
- **Title:** one short line, the claim.
- **Body:** one plain sentence of proof.
- **Tags:** 0–3 short proof chips.
- **Final section:** the hero product, plus `cta.primary` and an optional `cta.secondary`.
