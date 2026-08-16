# VISUAL QC — human-eye pass

`_qc/REPORT.md` is GATE V's machine output and is overwritten on every run.
This file is the VISUAL QC LAW pass beside it: frames sampled, frames **read**,
nine-point rubric audited, defects and their fixes.

## Machine gates, final state

| Gate | Result |
|---|---|
| GATE P — human signs the narration | **PASS**, signed 2026-08-16; gate verified open with no override |
| GATE F — paperwork set present | pass (FACTCHECK · SHOTLIST · PROMPTS) |
| GATE L — beat-mix lint | `clean — beat mix OK` |
| GATE A — static pre-flight, 10 scenes | 10 clean / 0 warn / 0 error |
| GATE W — WCAG + margins + overlap, 10 scenes | 10 clean |
| GATE B — pixel layout audit, per scene | **CLEAN on all ten**, 17–22 snapshots each, 0 errors 0 warnings |
| GATE V — frame-level QC on the compiled cut | **28 frames · BLOCKER 0 · MAJOR 0** |
| motion histogram | drawon 4 · type-on 2 · kinetic 2 · isotype 2 · annotate 2 · stagger 1 · fade 1 — max lane 29%, under the ~40% cap, no warning |
| slots | **14/14 filled**, zero slates |
| runtime | 233.5 s (3:53) |

Every gate passed on the **first** full machine pass. That is because the ten
scenes were rendered as stills and read individually first — six defects were
caught and fixed there, before a single 4K frame was rendered.

## Frames read (not just sampled)

- **Pre-render, per scene:** all 10 Manim scenes as final-frame stills, read
  individually; B02, B04, B05, B07, B08 and B10 read a second time after fixes,
  and B08 a third time.
- **Asset review:** the morphology preview sheet read three times across the
  generator's three tuning passes, plus the 84-galaxy field sheet.
- **Post-render:** `_qc/contact_sheet.png` (16 frames spanning B00→B07 at 50%
  and 85%) read on the compiled cut.

## Nine-point rubric

| # | Check | Verdict |
|---|---|---|
| 1 | Edge bleed / clipping | clean — every scene inside x ±6.15, y ±3.30 against a ±6.4 / ±3.6 safe area |
| 2 | Title-safe margins | clean — the band plan (title +3.02, cite −3.20, bug −3.12) holds on all 10 Manim beats |
| 3 | Container overflow | clean — every variable-length string goes through `_fit()` before positioning |
| 4 | Collision | **fixed** — B02's punch line collided with the closing line (removed as duplicative); B08's bus ran through the degree labels (drops now start below them); B05's caption sat too close to a chip (nudged) |
| 5 | Offscreen anchors | clean — no repeat of Ep. 03's off-frame bar label; B09's counters are centre-anchored inside their column |
| 6 | Legibility | clean — body ≥ 18pt Manim (~26px at 1080), titles 36, hero numbers 52–98. Terracotta never used as body text; accented words use `#A44A32` |
| 7 | Brand bug placement | clean — wordmark bottom-right inside title-safe on all 10 Manim beats, folder chip on B00/B12, full handle on B13 |
| 8 | Aspect | clean — 16:9, `fit: crop`, no letterboxing; galaxy cutouts are square and framed, never stretched |
| 9 | Canvas fill | clean — 0 underfill flags. The two shared components fixed during Ep. 03 (`ClaudeTitleOutro`, `ClaudeVerdictArtifact`) carry their fixes here |

## Defects found and fixed, in order

**Asset generation (3):**

1. **Every cutout blown to white**, no visible spiral structure — the light model
   accumulated in display space under an over-aggressive stretch. Rewritten to
   accumulate in linear flux with one fixed asinh (`SOFT=8`, `FMAX=1100`).
2. **Arms read as two commas, not arms** — too few, too bright, too thick. Pitch
   reduced, knot count raised to ~320 per arm, per-knot amplitude cut.
3. **Sky rendered mid-grey** — `SKY` had been set as a display level and the
   stretch lifted it. Dropped to a flux level of ~3.

**Scenes (6):**

4. **B02** — "Then train a network to predict it." collided with the closing
   line *and* said the same thing twice. Removed; folded into the closer.
5. **B04** — the 900,000 counter crowded the field sheet above it. Lowered.
6. **B05** — "your answer decides the next question" sat too close to the
   "how many arms?" chip. Moved left.
7. **B07** — the 100-mark vote grid filled **row-major**, so the "63 say bar" /
   "37 say no bar" labels beneath it contradicted the picture. Switched to
   column-major; left/right now matches the labels and the proportion bar.
   *This was the most consequential fix: the beat's whole job is to make the
   fraction legible, and the picture was arguing against its own caption.*
8. **B08** — rotating an `ImageMobject` in Manim turned each tile into a diamond,
   desynced it from its frame and overlapped its neighbours; four arrows crossed
   the tiles. Rotations pre-baked into the assets (which is what the real data
   augmentation does anyway), four feeds replaced by one bus and one arrow. A
   second pass moved the bus below the degree labels.
9. **B10** — "survey A" and "survey B" were the **same image**, which illustrated
   nothing when the entire claim is that the pixels differ. Survey B is now a
   generated shallower, coarser recording of the same galaxy.

## Known-good, but worth a human ear

- **B12 (handoff) runs 29.3 s** on a near-static composer — the longest static
  stretch in the reel, same shape as Ep. 03's. HANDOFF LAW requires the prompt
  be read verbatim and it is; the rubric staggers in at ~3.5 s and then the frame
  holds. If it drags, shorten the prompt rather than add motion.
- **B04 runs 20.3 s** and carries three facts (900,000 · 20,000/hr · 38 looks).
  It is the densest body beat. The closing line exists to tell the viewer which
  of the three actually matters.
- **The galaxy cutouts are the only dark elements in a cream film.** They read as
  plates on a page, which is intended, but they are a strong tonal contrast — worth
  confirming on a large screen that they do not feel like holes punched in the layout.
