# Combat presentation assets — 2026-09-14

**Later user correction:** generated Doll and Panda sprites are retired and have no
runtime references. Animal cursed corpses must use matching vanilla animal graphics,
including their directional views. Mechamaru/Absolute/Communication still use the
generated assets below. Retired files and prompts remain only as provenance.

Generated with the **built-in image_gen tool**, not the API/CLI fallback. Original
generated RGBA files were copied unchanged into the workspace; alpha verified and
all five sprites visually reviewed in RimWorld. No existing installed artwork was
replaced. Current sprites use Graphic_Single; directional views remain future work.

| Asset | Saved project path |
|---|---|
| Mechamaru | `Textures/JJK/Presentation/Mechamaru.png` |
| Panda | `Textures/JJK/Presentation/Panda.png` |
| Mode: Absolute | `Textures/JJK/Presentation/Absolute.png` |
| Ordinary doll | `Textures/JJK/Presentation/Doll.png` |
| Communication puppet | `Textures/JJK/Presentation/Communication.png` |

All prompts below are the final generation prompts. Each requested one asset.

## Mechamaru

Create one production game sprite for a RimWorld mod: Mechamaru wooden cursed puppet from Jujutsu Kaisen, full body centered, front-facing with slight overhead orthographic camera. Muted tan segmented wood and dark joints, cylindrical forearms, compact armored torso, angular head with dark eye slits, simple bold silhouette. RimWorld vanilla-inspired flat painted 2D pawn art, thick dark brown outlines, minimal shading, readable at 64 pixels. Standing neutral pose, both arms and legs visible but compact. Single isolated character ONLY, genuinely transparent alpha background, no floor, no shadow, no glow, no text, no frame. Square canvas, character occupies 85 percent height. This is a finished gameplay sprite, not a concept sheet.

## Panda

One finished transparent PNG sprite for a RimWorld mod: Panda the independent cursed corpse from Jujutsu Kaisen. Single full body front-facing compact bipedal black-and-white panda, slightly overhead orthographic camera, round white head, small round black ears, dark oval eye patches, broad black shoulders, round white belly, black forearms and stubby legs, friendly but tough neutral expression. RimWorld vanilla-inspired flat 2D painted game pawn art, thick dark outlines, simple bold shapes, minimal shading, readable at 64 pixels. No clothes or accessories. Character occupies 85 percent of square canvas height. Genuinely transparent alpha background, no floor, no shadow, no text, no glow, no frame, no additional characters. Finished gameplay sprite, not concept art.

## Mode: Absolute

Single transparent PNG gameplay sprite: Ultimate Mechamaru Mode Absolute from Jujutsu Kaisen adapted for RimWorld. Towering broad-shouldered wooden armored humanoid puppet robot, symmetrical front view from slightly overhead orthographic camera, bronze-tan segmented plating, huge round shoulder housings, massive cylindrical cannon forearms, compact masklike angular face, dark recessed eyes, thick mechanical torso and short powerful segmented legs. Distinctly MUCH bulkier and wider than an ordinary human-size puppet. RimWorld vanilla-inspired flat painted 2D pawn asset with bold dark outline and minimal shading, simple readable at 96 pixels. Single character occupying 85 percent square canvas, full body entirely visible. Neutral standing pose. Genuinely transparent alpha background; no floor, shadow, glow, effects, text, frame, scenery, or other characters.

## Ordinary doll

Create one production transparent game sprite for a RimWorld Jujutsu Kaisen mod: a small ordinary Yaga-style cursed corpse training doll, round stout purple and dusty mauve stuffed bear-like puppet, uneven stitched seams, button-like dark eyes, small ears, cloth patches and large padded fists. Neutral front-facing stance viewed slightly from above, full body entirely visible, simple compact legless RimWorld pawn silhouette with two short feet. Flat painted 2D RimWorld-inspired art, bold dark outline, very little shading, readable at 48 pixels. Character centered filling 80 percent square canvas. Genuine transparent alpha background, no floor, no shadow, no effects, no text, no frame, no other objects. Original doll design, not Panda.

## Communication puppet

Create one production transparent game sprite for a RimWorld Jujutsu Kaisen mod: tiny Mechamaru communication puppet, compact tan wooden robot with oversize angular mask-like head, small dark horizontal eyes, tiny segmented torso, stubby jointed arms, small feet, and a single short radio antenna. Distinct cute miniature messenger robot silhouette. Front-facing slightly overhead orthographic view, full body, flat 2D painted RimWorld-inspired sprite with thick dark outlines and minimal shading, readable at 40 pixels. Centered filling 80 percent square canvas. Genuinely transparent alpha background, no floor, shadow, effects, glow, text, frame or other objects. One character only.

## Sound provenance

`Tools/Generate-CombatAudio.py` synthesizes the 13 original cues from oscillators,
seeded noise and envelopes. No show dialogue, music, voice recordings or borrowed
samples. Outputs mono 16-bit 22050 Hz PCM WAVs in `Sounds/JJK/Combat` and writes
`1.6/Defs/SoundDefs/CombatSounds.xml`. Peak normalized to 65%; SoundDefs set gain,
distance attenuation and voice limits. Playback is throttled per cue/map at runtime.

All clips resolved and playback calls were accepted in GABS; subjective listening/mix
review remains. The speech cue is a stylized pulse, not spoken dialogue.
