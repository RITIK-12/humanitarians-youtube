# VISUAL QC — human-eye pass

`_qc/REPORT.md` is GATE V's machine output and gets overwritten on every run.
This file is the VISUAL QC LAW pass that sits beside it: frames sampled, frames
**read**, nine-point rubric audited, defects and their fixes.

## Machine gates, final state

| Gate | Result |
|---|---|
| GATE F — paperwork set present | pass (FACTCHECK · SHOTLIST · PROMPTS) |
| GATE L — beat-mix lint | `clean — beat mix OK` |
| GATE A — static pre-flight, 10 scenes | 10 clean / 0 warn / 0 error |
| GATE W — WCAG + margins + overlap, 10 scenes | 10 clean |
| GATE B — pixel layout audit, per scene | 0 errors, 0 warnings across all snapshots |
| GATE V — frame-level QC on the compiled cut | **28 frames · BLOCKER 0 · MAJOR 0** |
| motion histogram | drawon 3 · isotype 3 · type-on 2 · kinetic 2 · annotate 2 · stagger 1 · fade 1 — max lane 21%, under the ~40% cap, no warning |
| slots | **14/14 filled**, zero slates |

## Frames read (not just sampled)

Every one of these was opened and looked at, at 1920×1080 or better:

- **Pre-render, per scene:** all 10 Manim scenes rendered as final-frame stills and read individually — twice for B03, B05, B07, B09 after the first pass turned up defects.
- **Post-render, per beat:** `_qc/contact_sheet.png` (16 frames, B00→B07 at 50% and 85%), plus direct probes of B00, B11, B12, B13 and a late-beat sheet covering B09, B10, B11, B12 on the compiled master.

## Nine-point rubric

| # | Check | Verdict |
|---|---|---|
| 1 | Edge bleed / clipping | clean — every scene stays inside x ±6.15, y ±3.30 (safe is ±6.4 / ±3.6). One near-miss corrected: B03's `SINGLE DETECTOR` chip reached x≈6.30, moved to 4.70. |
| 2 | Title-safe margins | clean — the chrome band plan (title +3.02, cite −3.20, bug −3.12) holds on all 10 Manim beats; the four Remotion beats sit inside `SAFE` by construction. |
| 3 | Container overflow | clean — every variable-length string goes through `_fit()`, which scales to a declared max width before positioning. |
| 4 | Collision | **fixed, was the main defect class.** First pass had six text-on-text collisions (B03 cite vs observatory caption, B05 chip vs cite vs rate line, B06 body text vs station glyphs, B07 caption vs closing line, B09 cite vs closing rule, B10 closing line vs cite). All resolved by moving the citation to a dedicated band at y=−3.20 and giving each scene a fixed vertical band plan. |
| 5 | Offscreen anchors | **fixed** — B08's Livingston figure `379,805` ran off the right edge (bar max 5.2u + label). Bars now cap at 3.4u with the number left-aligned after them. |
| 6 | Legibility | clean — body labels ≥ 18pt Manim (~26px at 1080), titles 36, hero numbers 62–100. Terracotta is never used as body text (2.74:1 on cream); accented words use `#A44A32` (4.7:1). `GHOST` is strokes-only. |
| 7 | Brand bug placement | clean — `@HumanitariansAI` wordmark bottom-right inside title-safe on all 10 Manim beats, folder chip on B00/B12, full-size handle on B13. |
| 8 | Aspect | clean — 16:9 throughout, `fit: crop`, no letterboxing. |
| 9 | Canvas fill | **fixed** — two beats failed the 55% floor and both were shared-component defects, fixed at the root rather than waived: `ClaudeTitleOutro` (12% → 64%) and `ClaudeVerdictArtifact` (46% → 62%). See `../BUILD-LOG.md`. |

## Defects found and fixed, in order

1. **B02** — `one real signal` caption laid over the noise-tick field. GATE B TEXT-ON-CURVE error. *Fix:* the tick field now clears a hole where the caption goes (`CLEAR` rect) — the gate is satisfied and the caption is genuinely easier to read.
2. **B03** — bottom-left citation collided with the 70-observatory caption and dot row; the greying rectangle clipped the glitch spike; the `SINGLE DETECTOR` chip touched the crossed-out path. *Fix:* the observatory row was cut with the narration trim, the grey starts clear of the spike, and the right-hand column moved inward.
3. **B05** — the merger and the blip were drawn as obviously different shapes, which contradicted the beat's own claim. *Fix:* both are now drawn from one envelope function; only the drift differs. A prettier picture would have been a false one.
4. **B06** — station body text sat on top of the station glyphs. *Fix:* glyph zone raised to y 0.52–1.36, body text dropped to −0.42.
5. **B07** — `same event, four scales` overlapped the closing line; the rail stroke ran behind the chip labels. *Fix:* caption moved left, closing line moved right, and the rail is drawn as connectors *between* chips.
6. **B08** — Livingston's figure ran off frame (item 5 above).
7. **B09** — sorted tiles were occluded by the bins (z-order) and read as chimneys on the roof; the hand glyph was marooned from its label. *Fix:* tiles carry `z_index=6` and land inside their bins; the label moved next to the glyph.
8. **B13 / B11** — canvas-fill failures in shared components (item 9 above).

## Known-good, but worth a human ear

- **B12 (handoff) runs 25.5 s on a near-static composer.** HANDOFF LAW requires the prompt to be read aloud verbatim, and it is — the viewer reads along while the rubric staggers in at ~3.6 s. After that the frame holds. It is defensible and it is the longest static stretch in the reel; if it drags on playback, the lever is shortening the prompt, not adding motion.
- **B03 runs 19.8 s** and its Manim scene is slowed 1.30× to fill the beat. Nothing else exceeds 1.21× except B10 at 1.40×. All are inside the toolkit's 3× warning threshold, but B10's slow-down is visible if you look for it.
