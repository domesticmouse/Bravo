# Bravo M6 & M7 Rebuild — PCB Ordering, THT Parts Ordering & Combined Bringup TODOs

Unified checklist for ordering **both** [`M6-Rebuild`](../../M6-Rebuild/README.md) (`M6 // DISPLAY` buffered SMD LED board) and [`M7-Rebuild`](../../M7-Rebuild/README.md) (`PY32F071R1BU6TR` + dual-`MCP23S17` controller), sourcing all manual through-hole (THT) and mechanical parts in one combined order, and bringing both boards up together on the bench.

> **Assumed stack arrangement for bringup:** **M7 on bottom** (vertical female `2×20` headers on top `F.Cu`, switch tab protruding at the bottom edge, USB-C / barrel jack / SWD / `STACK PWR` accessible on the top edge) and **M6 on top** (vertical male `2×20` headers mounted on underside `B.Cu` pointing downward so the Matte Black + ENIG Gold Brutalist faceplate stays completely flush).

---

## 1. PCB & PCBA Ordering TODO (JLCPCB)

### 1.1 Pre-Order Local Verification

- [ ] Run local verification on **`M6-Rebuild`** (do **not** run `make pcb` or `make rebuild`, which would overwrite the 18 hand-polished nets in `bravo_m6.kicad_pcb`):
  ```bash
  make -C M6-Rebuild check test production
  ```
- [ ] Run local verification on **`M7-Rebuild`**:
  ```bash
  make -C M7-Rebuild check test production
  ```
- [ ] Confirm both production packages exist and are clean:
  - `M6-Rebuild/production/`: `Bravo_M6_gerbers.zip`, `bom.csv` (10 unique LCSC parts, 147 placements), `cpl.csv` (147/147 Top-only), `netlist.ipc`
  - `M7-Rebuild/production/`: `Bravo_M7_gerbers.zip`, `bom.csv` (36 unique LCSC parts, 83 placements), `cpl.csv` (83/83 Top-only), `netlist.ipc`

### 1.2 Order `M6-Rebuild` (`M6 // DISPLAY`) on JLCPCB

- [ ] Upload [`M6-Rebuild/production/Bravo_M6_gerbers.zip`](../../M6-Rebuild/production/Bravo_M6_gerbers.zip)
- [ ] Configure PCB fabrication settings:
  - **Layers:** 2-layer FR-4 (`139.70 × 91.44 mm`)
  - **PCB Thickness:** `1.6 mm`
  - **PCB Color (Soldermask):** **Matte Black** *(required for Brutalist artwork)*
  - **Silkscreen:** **White**
  - **Surface Finish:** **ENIG-RoHS (Immersion Gold)** *(mandatory — exposes gold `F.Mask` front-panel artwork)*
  - **Mark on PCB / Order Number:** Specify on bottom (`5×5 mm` JLCPCB QR placeholder is reserved on `B.SilkS`)
  - **Qty:** `5` PCBs (JLCPCB MOQ); assemble `2` or `5` boards
- [ ] Enable **PCB Assembly**:
  - **PCBA Type:** Economic or Standard *(check whether ENIG + Matte Black forces Standard PCBA on JLCPCB)*
  - **Assembly Side:** **Top Side Only** (`147` SMT parts; `8` Basic, `2` Extended; `0` bottom SMT parts)
  - Upload [`M6-Rebuild/production/bom.csv`](../../M6-Rebuild/production/bom.csv) and [`M6-Rebuild/production/cpl.csv`](../../M6-Rebuild/production/cpl.csv)
- [ ] Confirm all 10 LCSC parts match and are in stock (note `H601`, `H602` are intentionally excluded for hand-soldering).
- [ ] **Mandatory 3D SMT Preview Sign-Off (M6)** before adding to cart:
  - [ ] `C50989` (`U1–U8` — `SN74AHCT541PWR` TSSOP-20): Pin-1 dot/bevel matches PCB Pin-1 marker on all 8 ICs
  - [ ] `C84256` (`D1–D18` Red), `C2297` (`D19–D28` Green), `C2296` (`D29–D46` Yellow), `C965817` (`D47–D63` Blue), `C34499` (`D64` White): cathode band/green dot matches PCB cathode marker on every color group
  - [ ] Verify exposed ENIG gold artwork on `F.Mask` and crisp white `F.SilkS` legends in Gerber viewer

### 1.3 Order `M7-Rebuild` (Controller) on JLCPCB

- [ ] Upload [`M7-Rebuild/production/Bravo_M7_gerbers.zip`](../../M7-Rebuild/production/Bravo_M7_gerbers.zip)
- [ ] Configure PCB fabrication settings:
  - **Layers:** 2-layer FR-4 (`139.70 × 104.14 mm` overall, including `64.00 × 12.70 mm` bottom switch tab)
  - **PCB Thickness:** `1.6 mm`
  - **PCB Color (Soldermask):** **Matte Black** *(matches M6)* or Green
  - **Silkscreen:** **White**
  - **Surface Finish:** HASL (Lead-Free) or ENIG *(ENIG optional on M7; flat pads help `0.4 mm` QFN-64 soldering)*
  - **Mark on PCB / Order Number:** Specify on bottom (`5×5 mm` JLCPCB QR placeholder reserved on `B.SilkS`)
  - **Qty:** `5` PCBs (Standard PCBA minimum is `5` boards, or assemble `2–5` per JLCPCB current tier)
- [ ] Enable **PCB Assembly**:
  - **PCBA Type:** **Standard PCBA** *(required for `0.4 mm` pitch `PY32F071R1BU6TR` QFN-64)*
  - **Assembly Side:** **Top Side Only** (`83` SMT parts across `36` unique LCSC part numbers; `0` bottom SMT parts)
  - Upload [`M7-Rebuild/production/bom.csv`](../../M7-Rebuild/production/bom.csv) and [`M7-Rebuild/production/cpl.csv`](../../M7-Rebuild/production/cpl.csv)
- [ ] Confirm all 36 LCSC parts match and are in stock (note `J1`, `J3`, `J4`, `H701`, `H702` and DNP parts `R1`, `TP1–TP6` are intentionally excluded).
- [ ] **Mandatory 3D SMT Preview Sign-Off (M7)** before adding to cart:
  - [ ] `C7434411` (`U1` — `PY32F071R1BU6TR` QFN-64, `+270°` offset): Pin-1 dot matches PCB Pin-1 corner
  - [ ] `C128577` (`U10`, `U11` — `MCP23S17T-E/SS` SSOP-28, `+270°` offset): Pin-1 matches PCB
  - [ ] `C192893` (`U4` — `SL2.1A` SOIC-16, `+270°` offset): Pin-1 matches PCB
  - [ ] `C2977777` (`U8` — `CH340N` SOIC-8, `+270°` offset): Pin-1 matches PCB
  - [ ] `C368730` (`Y2` — `K3A120002010` 12 MHz 3225 crystal, `0°` offset): orientation verified
  - [ ] `C2894897` (`J2` — USB-C receptacle): centroid aligned with mounting tabs and edge overhang
  - [ ] Polarized parts sanity check: `D1–D5`, `U2`, `U3`, `U5`, `U6`, `U7`, `U9`, `Y1`, and tactile switches `SW2`, `SW3`, `SW701`, `SW703`

### 1.4 Checkout & Shipping

- [ ] Combine both `M6-Rebuild` and `M7-Rebuild` in one JLCPCB order to save shipping.
- [ ] Optionally attach LCSC THT parts (Section 2) or place a parallel LCSC order so THT headers arrive alongside the assembled PCBs.

---

## 2. Combined THT & Mechanical Parts Ordering TODO (M6 + M7)

All stacking headers on both M6 (`H601`, `H602`) and M7 (`H701`, `H702`) use **`1.00 mm` drills** (`PinHeader_2x20_P2.54mm_Vertical`), so standard `0.64 mm` square pins and stamped flat-pin stacking headers both fit cleanly.

> **Quantity guide:** Order the **"1 Pair"** column if you only plan to populate 1× M6 + 1× M7 (plus spares), or the **"5 Pairs"** column to populate all 5 boards from a JLCPCB MOQ batch.

### 2.1 LCSC Orderable THT Parts (M6 + M7 Combined)

| Board & Ref | Part / Function | Qty (1 Pair) | Qty (5 Pairs) | Primary LCSC # | MPN / Notes | Alternate LCSC # |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| **M6 `H601`, `H602`** | Vertical **Male `2×20`** 2.54 mm header *(mounts on M6 underside `B.Cu` pointing down)* | 2 | 10 | [`C725892`](https://www.lcsc.com/product-detail/C725892.html) | `X6521WV-2x20H-C60D30` (`6.0 mm` pin / `3.0 mm` tail) | Any standard `2×20` 2.54 mm vertical male header |
| **M7 `H701`, `H702`** *(Option 1 — M7 at bottom)* | Vertical **Female `2×20`** 2.54 mm socket *(mounts on M7 top `F.Cu` receiving M6)* | 2 | 10 | [`C42431846`](https://www.lcsc.com/product-detail/C42431846.html) | `PM2.54-2X20P-H85` (`8.5 mm` body / `3.2 mm` tail) | *See Section 2.2 if M7 must pass bus through below* |
| **M7 `J4`** | DC Barrel Jack (`7–12 V` center-positive, right-angle THT) | 1 | 5 | [`C720557`](https://www.lcsc.com/product-detail/C720557.html) | `DC-005-A200` (`5.5 × 2.1 mm`, 30 V / 3 A) | [`C16214`](https://www.lcsc.com/product-detail/C16214.html), [`C381116`](https://www.lcsc.com/product-detail/C381116.html) |
| **M7 `J1` + `J3`** | `1×40` Right-Angle Male 2.54 mm Pin Strip *(snap 4 pins for `J1` SWD + 2 pins for `J3` `STACK PWR` = 6 pins/board)* | 1 strip | 1 strip | [`C2685196`](https://www.lcsc.com/product-detail/C2685196.html) | `1×40` right-angle gold square pin strip (covers both `J1` and `J3` with plenty of spares) | [`C5224021`](https://www.lcsc.com/product-detail/C5224021.html) (or dedicated `1×4` [`C5360905`](https://www.lcsc.com/product-detail/C5360905.html)) |
| **M7 `J3` shunt** | 2.54 mm Jumper Cap (Open-Top) | 2 *(1 + spare)* | 10 | [`C5305`](https://www.lcsc.com/product-detail/C5305.html) | Bridges `+5V_LOCAL ↔ +5V_STACK` on `J3` | [`C100114`](https://www.lcsc.com/product-detail/C100114.html) (Closed-Top) |
| **M7 `TP1–TP6`** *(optional)* | 1.0 mm PTH Test Point Loops | 6 *(optional)* | 30 *(optional)* | [`C5199801`](https://www.lcsc.com/product-detail/C5199801.html) | `RH-5001` — optional; bare `1.0 mm` PTH holes can be probed directly without loops | Any `1.0 mm` test loop or spare resistor lead |

- [ ] Add M6 `H601`/`H602` vertical male `2×20` headers (`C725892`) to cart
- [ ] Add M7 `H701`/`H702` vertical female `2×20` headers (`C42431846`) — **or** use Section 2.2 extra-tall stackable headers instead
- [ ] Add M7 `J4` DC barrel jack (`C720557`)
- [ ] Add `1×40` right-angle header strip (`C2685196`) for M7 `J1` (`1×4`) and `J3` (`1×2`)
- [ ] Add `2.54 mm` jumper shunts (`C5305`) for M7 `J3`
- [ ] *(Optional)* Add `TP1–TP6` test point loops (`C5199801`)

### 2.2 External / Non-LCSC Stack & Mechanical Hardware

- [ ] ***(Only if M7 will sit mid-stack instead of bottom)*** Order **extra-tall stackable female `2×20`** headers (`8.5 mm` body, `~10–11 mm` tails, Raspberry Pi GPIO stacking style) from DigiKey / Mouser / AliExpress (`2` per board) instead of `C42431846`.
- [ ] **M3 Standoffs & Screws (`MH1–MH4`):**
  - M6 + M7 mated directly with `C42431846` (`8.5 mm` female body on M7) + `C725892` (`2.5 mm` male insulator on M6) gives an **`~11.0 mm`** inter-board gap.
  - [ ] Order **4× M3×11 mm** (or M3×10 mm + 1 mm nylon washers) F-F or M-F nylon/brass hex standoffs for the M7↔M6 gap
  - [ ] Order **4× M3×6 mm** (or M3×8–10 mm) bottom feet/standoffs under M7 so `H701`/`H702` solder tails don't scratch the desk
  - [ ] Order **8× M3×5 mm or M3×6 mm** machine screws (and nuts if using F-F standoffs)

### 2.3 Bench Tools & Accessories Check (Before Boards Arrive)

- [ ] **USB-C data cable** (verify it carries `D+/D-`, not charge-only)
- [ ] **7–12 V DC center-positive `5.5 × 2.1 mm` power supply** *(optional, for testing `J4`/`U3`/`U7` barrel power path)*
- [ ] **Digital multimeter** (continuity + DC voltage)
- [ ] **Oscilloscope or logic analyzer** *(optional, for `LED_NOE` 1 kHz PWM slew-rate check and `CLK`/`SPI2` inspection)*
- [ ] ***(Optional, only if using `J1` SWD)*** A **`5 V`-tolerant SWD probe** — **NEVER connect a `3.3 V`-only ST-Link/DAPLink to `J1`**, as M7 runs permanently at `+5V`!

---

## 3. Combined Board Bringup TODO (M7 + M6 Together)

Work through these phases in strict order: **Inspect → Solder THT → Bring up M7 alone → Check M6 alone → Mate M6 onto M7 → Full 64-LED + PWM Dimmer + Button verification**.

### Phase A — Receiving Inspection & THT Soldering

#### Visual Inspection (Before Soldering Anything)
- [ ] **M6-Rebuild:** Inspect `U1–U8` (`SN74AHCT541PWR` TSSOP-20) for Pin-1 orientation and solder bridges; spot-check LED (`D1–D64`) polarity marks and resistor soldering; verify Matte Black + ENIG Gold front panel has no mask defects.
- [ ] **M7-Rebuild:** Inspect `U1` (`PY32F071R1BU6TR` QFN-64), `U10`/`U11` (`MCP23S17` SSOP-28), `U4` (`SL2.1A`), `U8` (`CH340N`), `U7`/`U9` (`TPS2116` SOT-583-8), and `J2` (USB-C) under magnification for bridges, tombstones, or Pin-1 misalignment.

#### THT Soldering
- [ ] **Solder M7 THT parts** (all mounted on **top `F.Cu`**):
  - [ ] `J4` (DC barrel jack, top edge)
  - [ ] `J1` (`1×4` right-angle SWD header, pins facing outward `-Y` on top edge)
  - [ ] `J3` (`1×2` right-angle `STACK PWR` header, pins facing outward `-Y` on top edge; **leave shunt OFF for initial power-on**)
  - [ ] `H701` (`LH`) and `H702` (`RH`) vertical **female `2×20`** headers on top `F.Cu` (tack 2 opposite corners, verify squareness/plumb before soldering all 80 pins)
  - [ ] *(Optional)* `TP1–TP6` test loops
- [ ] **Solder M6 THT parts** (mounted on **bottom `B.Cu`**):
  - [ ] Dry-fit `H601` (`LH`) and `H602` (`RH`) vertical **male `2×20`** headers onto **M7's `H701`/`H702` female sockets**, then set M6 down onto the pins (M6 front display facing UP, header plastic bodies underneath M6).
  - [ ] Tack 2 opposite corner pins on `H601` and `H602` while M6 is mated to M7 so the 80 pins are guaranteed perfectly aligned and strain-free, then unmate and solder the remaining 76 pins from M6's top side (keep solder fillets neat and flux cleaned off the Matte Black/ENIG front!).
- [ ] Clean flux residue with IPA and inspect all 160+ THT joints for bridges or cold joints.

### Phase B — Standalone M7 Bringup (M6 Unmated, `J3` Shunt OFF)

#### 1. Unpowered Continuity / Short Checks (M7)
- [ ] Multimeter continuity/resistance check between `TP3 (GND)` and each rail (confirm no dead short `< 100 Ω`):
  - [ ] `TP1 (VBUS)` to `GND`
  - [ ] `TP2 (LDO_5V)` to `GND`
  - [ ] `TP6 (+5V)` to `GND`
  - [ ] `TP4 (VCCA)` to `GND`
  - [ ] `TP5 (+5V_STK)` to `GND`
  - [ ] `+3V3` (at `C12` or `U2` pin 5) to `GND`

#### 2. First Power-On via USB-C (`J2`, `J3` Shunt OFF)
- [ ] Plug USB-C data cable into `J2` (keep hand near cable to unplug if anything gets hot).
- [ ] Verify status power LEDs illuminate immediately:
  - [ ] `D3` (Red `5V`) ON
  - [ ] `D4` (Red `3V3`) ON
- [ ] Measure voltages referenced to `TP3 (GND)`:
  - [ ] `TP1 (VBUS)` = `4.80–5.25 V`
  - [ ] `TP6 (+5V)` = `4.75–5.20 V`
  - [ ] `TP4 (VCCA)` = `4.75–5.20 V`
  - [ ] `+3V3` (`C12`) = `3.20–3.40 V`
  - [ ] `TP5 (+5V_STK)` = `~0 V` *(isolated because `J3` shunt is OFF)*
  - [ ] `TP2 (LDO_5V)` = `~0 V` *(no barrel supply connected)*
- [ ] Verify USB enumeration on host computer (e.g., `ioreg -p IOUSB -l -w 0` on macOS or `lsusb` on Linux):
  - [ ] **`SL2.1A`** USB 2.0 Hub (`U4`) enumerates
  - [ ] **`CH340N`** USB-UART bridge (`U8`) enumerates as a serial port (`/dev/cu.wchusbserial*` or `/dev/ttyUSB*`)

#### 3. Barrel Jack & Power-Path Failover Check (`J4`, `U3`, `U7`, `U9`, `J3`)
- [ ] *(Optional if using barrel supply)* Plug `7–12 V` DC center-positive supply into `J4` while USB-C is connected:
  - [ ] Measure `TP2 (LDO_5V)` = `4.90–5.10 V` (`U3` `LDL1117S50R` regulating cleanly)
  - [ ] Unplug USB-C → `D3` and `D4` stay lit without glitch (`U7` prioritizes `LDO_5V`)
  - [ ] Replug USB-C and unplug barrel supply → `D3` and `D4` stay lit (`U7` seamlessly falls back to `VBUS_FUSED`)
- [ ] Fit `J3` (`STACK PWR`) shunt → measure `TP5 (+5V_STK)` = `4.75–5.20 V` (matches `TP6`). Leave `J3` fitted for stacked operation unless testing external stack power.

#### 4. Host Toolchain Setup & USB-HID ROM-ISP Verification
- [ ] Install the `bravo_m7` Arduino board package and `puyaisp` venv (from `M7-Rebuild/software/`):
  ```bash
  cd M7-Rebuild/software
  python3 tools/install.py --sketchbook "<your-arduino-sketchbook>"
  ```
- [ ] Enter factory USB-HID ROM-ISP mode on M7: **hold `SW3 (BOOT)`, tap `SW2 (MCU RST)`, release `SW3`**.
- [ ] Confirm USB-HID bootloader enumerates as **`VID:PID = ffff:0448`** (via `M7-Rebuild/software/tools/.venv/bin/python M7-Rebuild/software/scripts/hw_isp.py wait --timeout 30` or USB device list).

#### 5. Firmware Smoke Tests (M7 Standalone)
- [ ] **Blink (`examples/Blink`):**
  - [ ] Select board **Bravo M7 Controller (`bravo_m7`)**, Clock Source **`72 MHz (24 MHz HSE x PLL x3)`** (default), upload over USB-HID, tap `SW2 (MCU RST)`.
  - [ ] Verify green `D2` (`LED_BUILTIN`, `PF9`, active-LOW) blinks cleanly at `1 Hz`.
- [ ] **ClockCheck (`examples/ClockCheck`) — verifies `Y1` `24 MHz` HSE + `72 MHz` PLL + `CH340N` Serial:**
  - [ ] Enter ROM-ISP (`SW3` + `SW2`), upload `ClockCheck`, tap `SW2 (MCU RST)`.
  - [ ] Verify `D2` shows **double-blink heartbeat** (`PASS_HSE`, not `10 Hz` rapid flutter).
  - [ ] Open Serial Monitor on the `CH340N` port at **`115200` baud 8N1** and confirm output:
    `ClockCheck: status=PASS_HSE sysclk=PLL pllsrc=HSE pllmul=3 hse_rdy=1 core_hz=72000000 target_hz=72000000 hse_hz=24000000 btn=LOW`
  - [ ] Hold `SW701 (MANUAL CLK)` and confirm `btn=HIGH` appears in the `ClockCheck` serial line (verifies `SW701` active-HIGH input + `R701`/`C36` debounce).

### Phase C — Standalone M6 Pre-Mate Checks (Unpowered)

- [ ] Continuity/resistance check on M6 before mating onto M7:
  - [ ] `H601.1 (GND)` to `H601.2 (+5V)`: confirm no dead short (resistance rises as `C9`/`C10` `47 µF` bulk caps charge)
  - [ ] `H602.21 (LED_NOE)` to `H601.1 (GND)`: confirm **`~10 kΩ`** (`R65` pull-down)
  - [ ] `H602.21 (LED_NOE)` to `U1.1` (and `U8.1`): confirm `~0 Ω` continuity
  - [ ] `H601.1 (GND)` to `U1.19` (`/OE2`): confirm `~0 Ω` continuity
- [ ] Visually double-check M6 `H601`/`H602` male pin alignment (no bent pins) and verify `H601` (`LH`) aligns with M7 `H701` (`LH`) and `H602` (`RH`) aligns with M7 `H702` (`RH`).

### Phase D — Mated M6 + M7 Bringup

#### 1. Power-On Mated Stack
- [ ] **Disconnect all power from M7** (unplug USB-C and barrel jack).
- [ ] Confirm **`J3` (`STACK PWR`) shunt is FITTED** on M7 so M7 supplies `+5V` to M6 via `H701.2` / `H601.2`.
- [ ] Carefully mate **M6 on top of M7** (`H601 ↔ H701`, `H602 ↔ H702`), verifying every pin enters its socket without shifting by a row or column.
- [ ] Plug USB-C into M7 `J2` and observe:
  - [ ] M7 `D3` (`+5V`) and `D4` (`+3V3`) stay bright; `F1` polyfuse stays cool
  - [ ] M6 **`D64` (White `+5V` LED)** illuminates immediately
  - [ ] Measure M7 `TP5 (+5V_STK)` ≥ `4.70 V` under load

#### 2. 62-LED Sweep + `MCP23S17` + Buttons (`Bravo_Part3_LED_Board`)
- [ ] Enter ROM-ISP (`SW3` + `SW2`), upload [`Bravo_Part3_LED_Board`](../../M7-Rebuild/software/examples/Bravo_Part3_LED_Board/Bravo_Part3_LED_Board.ino) (with `bravo_m7`, `72 MHz`), open Serial Monitor at `115200` baud, and tap `SW2 (MCU RST)`.
- [ ] Watch the full sequential LED sweep on M6 and confirm every LED lights in order with zero stuck-ON, dead, or swapped channels:
  - [ ] **Register A (8× Red `D8 → D1`, `A0 → A7`)** — verifies M7 `U10` (`MCP23S17` `0b000` GPA) + `SPI2` + M6 `U2`
  - [ ] **Register B (8× Red `D16 → D9`, `B0 → B7`)** — verifies M7 `U10` (`MCP23S17` `0b000` GPB) + M6 `U6`
  - [ ] **Data Bus (8× Green `D26 → D19`, `BUS0 → BUS7`)** — verifies M7 native GPIOs + M6 `U4`
  - [ ] **Clock & Flags (`CLK` Blue `D47`, `FLC` Green `D27`, `FLN` Red `D17`, `FLZ` Yellow `D45`)** — verifies `CLK_OUT` (`R33`) + M6 `U8`
  - [ ] **Address Bus (16× Yellow `D44 → D29`, `ADD0 → ADD15`)** — verifies M7 `U11` (`MCP23S17` `0b001` GPA/GPB) + M6 `U1` & `U3`
  - [ ] **Control Signals (16× Blue `D63 → D48`: `#BO`, `#BI`, `#AO`, `#AI`, `#RO`, `RI`, `MI`, `HI`, `#EO`, `ES`, `EC`, `#IC`, `TR`, `CEME`, `CO`, `CI`)** — verifies all 16 control lines (both active-HIGH source and active-LOW sink LEDs) + M6 `U5` & `U7`
- [ ] Test bottom-tab interactive switches while `Bravo_Part3_LED_Board` is in `loop()`:
  - [ ] Press **`SW701` (`MANUAL CLK`)** → Serial Monitor prints `Manual Clock Pressed` (once per press, cleanly debounced)
  - [ ] Press **`SW703` (`SYS RST`)** → Serial Monitor prints `System Reset Pressed` **AND** M6 **Red `D18` (`#RST`)** illuminates while held!

#### 3. Remaining 2 LEDs (`RX`, `TX`), `bravoMcpHealthy()` & `LED_NOE` PWM Dimmer Verification
Because `Bravo_Part3_LED_Board` does not toggle `RX`, `TX`, or `LED_NOE`, run a short verification sketch using `<BravoM7.h>` that:
1. Prints `bravoMcpHealthy()` (`1` = both `U10` and `U11` passed `IOCON` readback).
2. Drives `BRAVO_UART_RX` (`PC10`) LOW → verify M6 **Green `D28` (`RX`)** lights (active-LOW sink), then returns it to `INPUT`.
3. Drives `BRAVO_UART_TX` (`PC11`) LOW → verify M6 **Yellow `D46` (`TX`)** lights (active-LOW sink), then returns it to `INPUT`.
4. Drives a visible pattern on `BUS0..7` / `A0..7` / `ADD0..15` and sweeps **`bravoSetLedBrightness(percent)`**:
   - [ ] Boot default (`PB8` Hi-Z) → M6 LEDs at **100% brightness** via `R65` (`10 kΩ` pull-down)
   - [ ] `bravoSetLedBrightness(0)` → all 63 buffered LEDs (`D1–D63`) **completely OFF**; White `D64` (`+5V`) **remains ON**
   - [ ] `bravoSetLedBrightness(10)`, `25`, `50`, `75`, `100` → smooth, flicker-free dimming at `1.000 kHz`
   - [ ] `bravoReleaseLedDimmer()` → returns `PB8` to Hi-Z and M6 immediately returns to 100% ON
- [ ] *(Optional scope check)* Probe `LED_NOE` at M6 `U1.1` (or `H602.21`) during `bravoSetLedBrightness(50)`:
  - [ ] Confirm `1.000 kHz` square wave, clean `0 V` / `5 V` levels, and edge slew rate `Δt/Δv ≤ 20 ns/V` (expected `~12–13 ns/V` through M7 `R35 = 220 Ω`).

#### 4. Optional Checks & Final Mechanical Assembly
- [ ] *(Optional)* Verify `5 V`-tolerant SWD attach on `J1` (`1: GND`, `2: SWCLK`, `3: SWDIO`, `4: +5V`) — **skip if you only have a `3.3 V` probe**.
- [ ] Measure the actual mated board-to-board gap between M7 and M6 with calipers, then install the 4× M3 standoffs and screws at `MH1–MH4` (plus 4× bottom feet under M7).
- [ ] Flash `Bravo_Base` (or leave `Bravo_Part3_LED_Board` loaded) so all bus pins default to safe `INPUT` / Hi-Z states before mating with the rest of the Bravo V1.0 stack.
- [ ] Mark bench-validation checkboxes complete in [`docs/plans/pwm-led-dimmer-todo.md`](pwm-led-dimmer-todo.md).
