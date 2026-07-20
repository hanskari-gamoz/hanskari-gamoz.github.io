# HansKari Gamoz — Worldgate identity

## Brand idea

**Worldgate** presents HansKari Gamoz as a studio that opens passages into strange new worlds.

- The two carved pillars subtly form an **H**.
- The circular portal suggests a **G**.
- The turquoise creature eye represents monsters, danger, curiosity, and the unknown.
- The pale winding path represents the player's journey into each game world.
- Uneven stone edges and gold cracks give the identity a handcrafted indie character rather than a corporate or esports appearance.

This identity is intentionally broader than *Survival Monsters Gun Imposter*: it fits survival, adventure, mystery, fantasy, and future games without tying the studio to one character or genre.

## Core palette

| Role | Color | Hex |
| --- | --- | --- |
| Portal background | Obsidian | `#07110F` |
| Carved-stone surface | Pine | `#10201E` |
| Rune/crack accent | Antique gold | `#E0A43B` |
| Path and primary text | Parchment | `#FFF0D3` |
| Creature-eye signal | Portal teal | `#5BD2BE` |

Gold communicates discovery and ancient craft. Teal is reserved for supernatural energy, interactive focus, and small highlights.

## Logo family and placement

| Asset | Dedicated placement |
| --- | --- |
| `assets/brand/hanskari-gamoz-logo-primary.png` | Homepage hero, press material, wide promotional placements |
| `assets/brand/hanskari-gamoz-mark.png` | Footer, profiles, large square placements, studio avatar |
| `assets/brand/hanskari-gamoz-glyph.png` | Header/menu, compact UI, watermark and very small placements |
| `assets/brand/hanskari-gamoz-splash-logo.png` | Unity game splash; transparent and safely padded |
| `assets/brand/favicon-32.png` | Browser tabs |
| `assets/brand/favicon-192.png` | Web app and Android home-screen metadata |
| `assets/brand/apple-touch-icon.png` | Apple home-screen bookmark |
| `assets/img/og-image-v2.jpg` | Social sharing and link previews |

The approved generated source is archived at `assets/brand/proposals/main-logo-worldgate-source.png`. The cleaned transparent master is `assets/brand/proposals/main-logo-worldgate-proposal.png`.

## Clear space and minimum sizes

- Keep clear space around the main logo equal to at least the height of the turquoise eye.
- Do not use the detailed primary logo below 300 CSS pixels wide.
- Do not use the complete Worldgate emblem below 72 CSS pixels.
- Use the eye-and-path glyph for sizes below 72 pixels.
- Preserve each asset's aspect ratio and transparent padding.

## Do not

- Separate the eye, path, and portal into unrelated colors.
- Stretch, rotate, crop, bevel, or add a heavy glow to the artwork.
- Put the logo on a bright or visually busy background without a dark overlay.
- Add a gamepad, weapon, monster character, or game title to the permanent studio identity.
- Combine the studio artwork into the Unity logo or recreate the Unity logo.

## Unity splash setup

Use the provided splash asset as the studio logo and let Unity render its official logo separately.

1. Copy `assets/brand/hanskari-gamoz-splash-logo.png` into the Unity project's `Assets/Brand/` folder.
2. Set **Texture Type** to **Sprite (2D and UI)** and **Sprite Mode** to **Single**.
3. Open **Edit > Project Settings > Player > Splash Image**.
4. Add the HansKari Gamoz sprite to **Logos**.
5. Keep **Show Unity Logo** enabled when required by the Unity license in use.
6. Choose **Unity Logo Below** for a composed splash, or **All Sequential** for separate screen time.
7. Use an obsidian (`#07110F`) background and the light-on-dark Unity logo style.

Do not bake a generated or downloaded Unity mark into the studio PNG. The engine-provided mark remains official, current, unmodified, and correctly spaced.

## Generation record

- Workflow: OpenAI built-in image generation for the approved Worldgate master, followed by chroma-key extraction and deterministic project-local crops, padding, resizing, icon composition, and social-card export.
- Prompt summary: a living portal formed by irregular carved pillars, a hidden `H` and `G`, a luminous creature eye, and a winding path; premium flat game-studio artwork in obsidian, gold, parchment, and teal; no gamepad, compass, shield, weapon, mascot, or resemblance to Unity.
