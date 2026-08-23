# VISUAL QC — human-eye pass

`_qc/REPORT.md` is GATE V's machine output and is overwritten on every run. This
is the VISUAL QC LAW pass beside it: frames sampled, frames **read**, nine-point
rubric audited, defects and fixes.

## Machine gates, final state

| Gate | Result |
|---|---|
| GATE P — human signs the narration | **PASS**, signed 2026-08-23; gate verified open with no override |
| GATE F — paperwork set present | pass (FACTCHECK · SHOTLIST · PROMPTS) |
| GATE L — beat-mix lint | `clean — beat mix OK` |
| GATE A — static pre-flight, 10 scenes | 10 clean / 0 warn / 0 error |
| GATE W — WCAG + margins + overlap, 10 scenes | 10 clean |
| GATE B — pixel layout audit, per scene | **CLEAN on all ten**, 12–28 snapshots each |
| GATE V — frame-level QC on the compiled cut | **28 frames · BLOCKER 0 · MAJOR 0** (after two failures — see below) |
| motion histogram | drawon 3 · annotate 3 · type-on 2 · kinetic 2 · isotype 2 · stagger 1 · fade 1 — max lane 21%, no warning |
| slots | **14/14 filled**, zero slates |
| runtime | 239.58 s (3:59) · −21.0 dB |

## Frames read (not just sampled)

- **Assets:** the 10-panel morphology preview read three times across the
  generator's tuning passes, plus the DM-time pair and the 60-tile sheet.
- **Pre-render, per scene:** all 10 scenes as final-frame stills, read
  individually; B02–B07 read a second time after fixes, B03 a third.
- **Post-render:** `_qc/contact_sheet.png` (16 frames, B00→B07 at 50% and 85%)
  read on the compiled cut, specifically to confirm the plots still read after
  the noise reduction.
- **Instrumented:** B03's ink mask measured numerically against GATE V's own
  algorithm to find the low-contrast cause rather than guessing at it.

## Nine-point rubric

| # | Check | Verdict |
|---|---|---|
| 1 | Edge bleed / clipping | clean — everything inside x ±6.15, y ±3.30 |
| 2 | Title-safe margins | clean — the band plan holds on all 10 Manim beats |
| 3 | Container overflow | **fixed** — B03's stacked DM trio overran the title and itself; B06's station-3 plots overran their card; B07's plots ran under the rail. All resized or relaid. |
| 4 | Collision | **fixed** — B02's sheet collided with three labels and the closer (sheet removed); B05's caption floated over the data; B06's sub-labels sat on card borders; B07's captions sat on frame edges. |
| 5 | Offscreen anchors | clean |
| 6 | Legibility | clean — body ≥18pt Manim, titles 36, hero numbers 46–98. Terracotta never body text; accents use `#A44A32`. |
| 7 | Brand bug placement | clean — bug on all 10 Manim beats, chip on B00/B12, full handle on B13 |
| 8 | Aspect | clean — 16:9, plots framed at native aspect, never stretched |
| 9 | Canvas fill | clean — 0 underfill flags |

## The one that mattered: a mispositioned ring

B04's whole job is to point at the single astronomical candidate in a field of
336. The terracotta ring was **two tiles away from it** — worse than no ring,
because it confidently marks the wrong thing. It is now derived from the same
grid the generator used (`_tile_centre()`), so it cannot drift again.

## The GATE V low-contrast failure

Ten MAJOR defects across five plot-heavy beats, twice, with identical numbers on
the retry. Two independent causes, both diagnosed by measuring rather than
guessing (full detail in `../BUILD-LOG.md`):

1. **The red channel.** GATE V's ink threshold is per-channel against a coarsely
   quantised page colour whose red lands near 248. The page is warm; my panels
   are neutral. A neutral pixel only has to fall to ~223 to count as ink, so
   **71% of B03's "ink" was near-white plot noise**, pulling the mean ink
   luminance to 0.73 against a 0.92 background — separation 0.19 against a 0.30
   floor. Lowering the noise put panel ink at **1.36%** of pixels, and the
   features read better for it.
2. **Manim's cache.** The retry produced byte-identical numbers because Manim's
   cache key does not hash the contents of images a scene loads. `media/videos/`
   had to be deleted, not just `manim/*.mp4`.

Neither was fixed by relaxing the gate. `ART_STRICT=0` was available throughout
and was not used.

## Known-good, but worth a human ear

- **B12 (handoff) runs 28.7 s** on a near-static composer — the longest static
  stretch, same shape as Eps. 03–04. The prompt is long because HANDOFF LAW
  requires it read verbatim.
- **B06 runs 22.1 s** and carries five stations plus the clock. It is the densest
  beat in the reel; if it feels crowded on playback, splitting the clock into its
  own beat is the fix.
- **The plot noise is deliberately faint.** It reads as a clean published figure
  rather than raw telescope data. That was forced by the gate, and I think it
  looks better, but it is a visible departure from what a real waterfall looks
  like — worth a look on a large screen.
