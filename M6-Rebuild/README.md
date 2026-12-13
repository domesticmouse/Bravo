# Bravo M6 Rebuild — Buffered SMD LED Display Board (`M6 // DISPLAY`)

A clean-sheet, JLCPCB-ready 2-layer SMD drop-in replacement for the stock Bravo V1.0 M6 LED Board (`Bravo V1.0 - M6 V1.1`). It buffers all 63 monitored bus signals through eight **TI SN74AHCT541PWR** octal line drivers (`U1–U8`) driving 64 surface-mount `0805` LEDs (`D1–D64`), with Brutalist **Matte Black + ENIG Gold `F.Mask` + White `F.SilkS`** front-panel artwork.

It preserves the exact `139.70 × 91.44 mm` Bravo stack envelope, 4× M3 mounting holes (`MH1–MH4`), 4× optical fiducials (`FID1–FID4`), and full 80-pin stacking bus (`H601` LH, `H602` RH, `1.00 mm` drills). All buffer `/OE1` pins share `LED_NOE` on `H602.21` (`RH.21`) with a `10 kΩ` pull-down (`R65`, defaulting to 100% ON) for optional global PWM dimming or blanking from M7.

---

## Board Renders

| Top (Populated) | Top (Unpopulated) | Bottom |
| :---: | :---: | :---: |
| ![Top Populated](docs/images/top-populated.png) | ![Top Unpopulated](docs/images/top-unpopulated.png) | ![Bottom](docs/images/bottom.png) |

Schematic PDF: [`bravo_m6.pdf`](bravo_m6.pdf)

---

## Directory Contents

### Source Scripts & Automation

| File | Purpose |
| :--- | :--- |
| [`bravo_m6.py`](bravo_m6.py) | SKiDL circuit definition (80-pin bus mapping, 8× `SN74AHCT541PWR`, 64× LED/resistor channels, `LED_NOE` pull-down); generates `bravo_m6.net`, `bravo_m6_bom.xml`, and `jlcpcb_bom.csv` |
| [`bravo_m6_sch.py`](bravo_m6_sch.py) | Wired single-sheet A3 KiCad 10 schematic generator (`bravo_m6.kicad_sch` + `bravo_m6.pdf`) |
| [`bravo_m6_pcb.py`](bravo_m6_pcb.py) | Programmatic KiCad `pcbnew` PCB generator (placement, routing, GND pours, silkscreen, and panel artwork import) — **see hand-polished PCB warning below before running** |
| [`bravo_m6_sklib.py`](bravo_m6_sklib.py) | Auto-generated SKiDL symbol library cache |
| [`export_jlcpcb_cpl.py`](export_jlcpcb_cpl.py) | Converts KiCad front-side `.pos` CSV into JLCPCB-formatted `production/cpl.csv` with Pin-1 rotation offsets and strict 1:1 BOM parity checks |
| [`test_m6_tooling.py`](test_m6_tooling.py) | Unit and live-PCB regression tests for BOM/CPL parity, pinout, and tooling invariants |
| [`Makefile`](Makefile) | End-to-end build, verification, rendering, and fabrication export targets |

### KiCad Project & Generated Artifacts

| File / Directory | Purpose |
| :--- | :--- |
| [`bravo_m6.kicad_pcb`](bravo_m6.kicad_pcb) | **Authoritative PCB layout** (KiCad 10, includes hand-polished traces and integrated `M6 // DISPLAY` panel artwork) |
| [`bravo_m6.kicad_sch`](bravo_m6.kicad_sch) | Wired KiCad 10 schematic (100% ERC-clean and parity-matched to `bravo_m6.kicad_pcb`) |
| [`bravo_m6.kicad_pro`](bravo_m6.kicad_pro) / [`bravo_m6.kicad_prl`](bravo_m6.kicad_prl) | KiCad 10 project rules/settings and local editor state |
| [`bravo_m6.net`](bravo_m6.net) / [`bravo_m6_bom.xml`](bravo_m6_bom.xml) | SKiDL-generated KiCad netlist and XML BOM |
| [`bravo_m6.pdf`](bravo_m6.pdf) | Exported schematic PDF |
| [`jlcpcb_bom.csv`](jlcpcb_bom.csv) | Source JLCPCB SMT BOM (10 unique LCSC parts, 147 placements) |
| [`production/`](production/) | Fabrication upload package: `Bravo_M6_gerbers.zip`, `bom.csv`, `cpl.csv`, `netlist.ipc` |
| [`panel_art/`](panel_art/) | Brutalist front-panel artwork SVGs (`front_silkscreen.svg`, `front_soldermask.svg`), Inkscape generator (`generate_option_b.py`), previews, and live ENIG/silkscreen auditor (`audit_m6_panel_art.py`) — see [`panel_art/README.md`](panel_art/README.md) |
| [`datasheets/`](datasheets/) | Local manufacturer PDFs for all 10 LCSC BOM parts plus `manifest.json` |
| [`docs/images/`](docs/images/) | High-resolution KiCad 3D renders (`top-populated.png`, `top-unpopulated.png`, `bottom.png`) |

---

## JLCPCB Fabrication & Assembly Settings

| Parameter | Setting |
| :--- | :--- |
| **Layers** | 2-layer FR-4 (`F.Cu` / `B.Cu`) |
| **Board Thickness** | `1.6 mm` |
| **Board Dimensions** | `139.70 × 91.44 mm` |
| **Surface Finish** | **ENIG (Immersion Gold)** — required for the exposed `F.Mask` gold front-panel artwork |
| **Soldermask / Silkscreen** | **Matte Black / White** (5×5 mm JLCPCB QR placeholder reserved on `B.SilkS`) |
| **Assembly Side** | **Top Side Only (`F.Cu`)** — 147 populated SMT parts (10 unique LCSC parts: 8 Basic, 2 Extended), 0 bottom-side SMT parts |

### Production Upload Package (`production/`)

| File | Purpose |
| :--- | :--- |
| [`production/Bravo_M6_gerbers.zip`](production/Bravo_M6_gerbers.zip) | 9 Protel Gerbers (`F/B.Cu`, `F/B.Paste`, `F/B.SilkS`, `F/B.Mask`, `Edge.Cuts`) + Excellon PTH/NPTH drills & maps |
| [`production/bom.csv`](production/bom.csv) | JLCPCB SMT BOM — 10 unique LCSC parts, 147 SMT placements (manual THT headers excluded) |
| [`production/cpl.csv`](production/cpl.csv) | JLCPCB Pick-and-Place CPL — strict `147/147` 1:1 parity with `bom.csv`, 100% `Top` layer |
| [`production/netlist.ipc`](production/netlist.ipc) | IPC-D-356 bare-board electrical test netlist |

### Manual THT BOM (Hand-Solder After JLCPCB SMT Assembly)

| Ref | Value / Function | Footprint | Qty | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `H601` | `LH` (2×20 stack header) | `PinHeader_2x20_P2.54mm_Vertical` | 1 | Left Bravo stack bus header (`1.00 mm` drills) |
| `H602` | `RH` (2×20 stack header) | `PinHeader_2x20_P2.54mm_Vertical` | 1 | Right Bravo stack bus header (`1.00 mm` drills; pin 21 carries `LED_NOE`) |

### Pre-Order JLCPCB 3D SMT Preview Sign-Off

Before submitting a JLCPCB PCBA order, visually verify Pin-1 / cathode orientation in JLCPCB's 3D SMT assembly preview for:
- `C50989` (`U1–U8` — `SN74AHCT541PWR` TSSOP-20)
- `C2296` (`D29–D46` — Yellow 0805 LEDs)
- `C965817` (`D47–D63` — Blue 0805 LEDs)
- `C34499` (`D64` — White 0805 LED)

For the complete combined **M6 + M7 PCB/PCBA ordering, LCSC THT parts ordering, and bench bringup checklist**, see [`../docs/plans/m6-m7-ordering-and-bringup-todo.md`](../docs/plans/m6-m7-ordering-and-bringup-todo.md).

---

## Build & Verification Process

Run from the repository root (or omit `-C M6-Rebuild` when already inside `M6-Rebuild/`):

```bash
# Safe everyday targets (read bravo_m6.kicad_pcb without overwriting it)
make -C M6-Rebuild production   # Export Gerbers zip, BOM, CPL, and IPC-D-356 netlist
make -C M6-Rebuild check        # Run KiCad ERC, DRC (--refill-zones --schematic-parity), and ENIG/silk audit
make -C M6-Rebuild test         # Run tooling and live-PCB regression tests (test_m6_tooling.py)
make -C M6-Rebuild images       # Refresh docs/images/{top-populated,top-unpopulated,bottom}.png
make -C M6-Rebuild renders      # Refresh docs/images/*.png and export bravo_m6.pdf
make -C M6-Rebuild lint         # Run ruff check & format verification (py39 target on KiCad scripts)
```

Individual check targets are also available: `erc`, `drc`, `silk`, `gerbers`, `bom`, `cpl`, `ipc`, and `clean`.

---

## Special Case: Hand-Polished Traces (`bravo_m6.kicad_pcb` Is Source of Truth)

> [!IMPORTANT]
> Starting with commit `dec9ade` (`chore(m6): hand-polish PCB traces across 18 nets`), **`bravo_m6.kicad_pcb` contains manual KiCad PCB Editor trace polish that is not represented in `bravo_m6_pcb.py`**.
>
> **Do not run `make pcb` or `make rebuild`** unless you intentionally want to overwrite `bravo_m6.kicad_pcb` from `bravo_m6_pcb.py` and discard these hand edits.

### Hand-Polished Nets (18 Total)

The following nets were hand-cleaned in KiCad PCB Editor without moving any footprints (`157` unchanged) or vias (`355` unchanged):

- **Bus / Control / Ground (5):** `/CLK`, `/FLN`, `/FLZ`, `/RX`, `GND`
- **LED Cathode / Buffer Output Nets (13):** `Net-(D18-K)`, `Net-(D46-K)`, `Net-(D57-K)`, `Net-(D58-K)`, `Net-(U1-Y4)`, `Net-(U2-Y1)`, `Net-(U3-Y1)`, `Net-(U4-Y4)`, `Net-(U5-Y3)`, `Net-(U6-Y0)`, `Net-(U6-Y6)`, `Net-(U6-Y7)`, `Net-(U7-Y0)`

Summary of verified improvements over the generated baseline:
- Shortened all 18 nets (`1315 → 1271` segments, `803 → 754` arcs) with consistent trace widths.
- Eliminated 11 acute / `0.0°` doubled-back junctions and 7 tiny `< 0.05 mm` sliver segments.
- Improved `/CLK` reference-plane coverage (`20% → 50%`) and cleared `Net-(U3-Y0)` partial plane-gap EMC warning.
- Preserved `0` DRC violations (as saved and after `--refill-zones`), `0` unconnected items, `0` schematic parity issues, and full `make silk` ENIG clearance pass (`0.900 mm` min to non-GND `F.Cu` and vias).

### Safe Workflow for Future Edits

| Change Type | Recommended Workflow |
| :--- | :--- |
| **Trace, via, silkscreen, or zone tweaks** | Edit `bravo_m6.kicad_pcb` directly in KiCad → refill zones (`B`) → save → run `make -C M6-Rebuild check test production images` |
| **Schematic / netlist changes** | Update `bravo_m6.py` → run `make -C M6-Rebuild netlist schematic` → in KiCad PCB Editor run **Tools → Update PCB from Schematic (`F8`)** to preserve the 18 hand-polished nets → refill zones (`B`) → run `make -C M6-Rebuild check test production images` |
| **Full programmatic regeneration** | Only run `make -C M6-Rebuild pcb` / `make -C M6-Rebuild rebuild` if you first port the 18 hand-polished net routes into `bravo_m6_pcb.py` (or intentionally want to reset to the script-generated routing) |
