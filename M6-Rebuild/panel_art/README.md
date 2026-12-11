# Bravo M6 — Brutalist Panel Artwork (`M6 // DISPLAY`)

Dark Techno / Brutalist front-panel artwork redesign (**Matte Black + ENIG Gold `F.Mask` + White `F.SilkS`**) for the `139.70 × 91.44 mm` Bravo M6 SMD LED Board (`M6-Rebuild/bravo_m6.kicad_pcb`).

**Status:** Integrated into `bravo_m6.kicad_pcb` (`498` `F.SilkS` polygons, `61` `F.Mask` polygons across `35` ENIG regions, `0` legacy front-silkscreen footprint texts) and verified via `make silk` (`audit_m6_panel_art.py`).

## Saved Files

- **Production Fabrication SVGs (Option B — `M6 // DISPLAY`, `1:1 mm` Plain SVG, paths only, `#registration_frame` `(0,0)→(139.70,91.44)`):**
  - `front_silkscreen.svg` — White `F.SilkS` (`#000000` fab fill, `0` live text nodes, `0` stroked nodes)
  - `front_soldermask.svg` — ENIG Gold `F.Mask` (`#C89B3C` fab fill, `0` live text nodes, `0` stroked nodes, `path-difference` knocked-out `M6 // DISPLAY` and `8-BIT DATA BUS` slabs)
- **Generators, Auditor & Geometry Snapshot:**
  - `generate_option_b.py` — Reproducible generator for `front_silkscreen.svg` and `front_soldermask.svg` (via Inkscape 1.4+ headless path outlining & boolean subtraction)
  - `audit_m6_panel_art.py` — Live PCB ENIG & silkscreen clearance auditor (invoked by `make silk` and `make check`)
  - `generate_previews.py` — Generates all three visual design-exploration previews
  - `m6_board_geometry.json` — Geometry snapshot (`157` footprints, `1,438` non-GND `F.Cu` tracks, `348` vias) exported for artwork clearance checks
- **Design Exploration Previews (`previews/`):**
  - `previews/option_a_bus_matrix.svg` / `.png` — Option A (`BRAVO // M6` Bus Matrix)
  - `previews/option_b_sys_map.svg` / `.png` — Option B (`M6 // DISPLAY` Brutalist System Map — selected)
  - `previews/option_c_monolith.svg` / `.png` — Option C (`BRAVO M6` Dark-Techno Monolith)

## Verified Live PCB Audit (`make silk`)

| Check | Measured | Status |
| :--- | :---: | :---: |
| Imported `F.SilkS` / `F.Mask` polygons | `498` / `61` (`35` SVG regions) | Pass |
| Legacy footprint `F.SilkS` texts | `0` | Pass |
| ENIG `F.Mask` ↔ non-GND `F.Cu` traces | `0.900 mm` min (`0` hits) | Pass (`>= 0.50 mm`) |
| ENIG `F.Mask` ↔ all vias | `0.900 mm` min (`0` hits) | Pass (`>= 0.50 mm`) |
| ENIG `F.Mask` ↔ SMD/THT pads (reflow safety) | `3.390 mm` min (`0` hits) | Pass (`>= 0.50 mm`) |
| ENIG `F.Mask` ↔ `Edge.Cuts` (`0.60 mm` copper pullback) | `1.500 mm` min (`0` hits) | Pass (`>= 0.60 mm`) |
| ENIG `F.Cu` `GND` copper backing coverage | `35/35` solid | Pass |
| `B.SilkS` texts & JLCPCB QR placeholder | `70` texts, `1` QR (`0` copper hits) | Pass |

## Verification Command

```bash
make -C M6-Rebuild silk
```
