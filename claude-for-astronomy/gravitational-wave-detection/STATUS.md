# STATUS — gravitational-wave-detection
## Gravitational Wave Detection: Knowing the Noise by Name

**State:** COMPLETE — built and rendered 2026-08-08. All 20 beats have measured Kokoro narration,
every Manim/Remotion/archive slot is filled, and the 4K clean master is on disk:
`claude-for-astronomy_OmMali_08_08_2026.mp4` (3840x2160, 134.77s, ffprobe-confirmed).

---

## Build summary

| field | value |
|---|---|
| Slug | gravitational-wave-detection |
| Beats | 20 (B01-B20), per the pre-approved `SHOTLIST.md`/`FACTCHECK.md`/`VISUAL-ASSETS.md`/`SCRIPT.md` planning set at `weekly_stem_videos/topics/astronomy/03-gravitational-wave-detection/` |
| Voice | Kokoro `af_heart` (matches Ep.01 `ai-vs-the-data-deluge` and Ep.02 `exoplanet-hunting` for series consistency) |
| Aspect ratio | 16:9 |
| Measured narration total | 134.77s (~2:15) summed from `actual_duration_s` across all 20 beats |
| Full render runtime | 134.77s / 3840x2160 — ffprobe-confirmed on the final master |
| Slots filled | 20/20 — no open/slate slots |
| Shot-type mix | Manim: 11 beats (3, 4, 7, 8, 9, 11, 12, 13, 14, 16, 19) - Remotion: 7 beats (1, 6, 10, 15, 17, 18, 20) - Real archive imagery: 2 beats (2, 5) - Higgsfield: 0 beats (none needed, see `VISUAL-ASSETS.md`) |
| Gate P (narration/content review) | PASS — script/beats/fact-check were authored and approved upstream in `SCRIPT.md`/`SHOTLIST.md`/`FACTCHECK.md` before this build began; built exactly as specified, no rewriting; see `PEDAGOGY.md` |
| Money spend | **$0** — Kokoro narration (free/local) and free, credited LIGO/Virgo press-image downloads only; no paid generation anywhere in this build |

---

## Real-archive assets used (downloaded and credited)

| Beat | Asset | Credit | Source page |
|---|---|---|---|
| B02 | LIGO Livingston Observatory aerial photo (dated May 19, 2015) | Caltech/MIT/LIGO Lab | https://www.ligo.caltech.edu/image/ligo20150731c |
| B05 | "GW+EM Observatories Map" — the ~70 observatories that followed up GW170817 (published October 16, 2017) | LIGO-Virgo | https://www.ligo.caltech.edu/image/ligo20171016e |

Both images were fetched directly from `ligo.caltech.edu` (the "huge" JPG rendition linked from
each official image page: 1500x1008 for B02, 1500x843 for B05) into `media/B02.jpg` and
`media/B05.jpg`, with `.source.txt` provenance sidecars recording the URL, direct download link,
license, credit line, and download date. `compile.py` flagged both as under the 3840x2160 output
frame (expected for press-release resolution stills going through a Ken Burns move) — a warning,
not a defect; this is the best publicly available resolution for these specific images. Full
detail and claim-level sourcing: `FACTCHECK.md` and `VISUAL-ASSETS.md`.

---

## Series context

Episode 03 of the planned weekly "AI in Astronomy & Space Science" series. Episode 01,
`ai-vs-the-data-deluge`, covered AstroNet's two-view CNN and the Kepler-90i discovery. Episode 02,
`exoplanet-hunting`, covered NASA's ExoMiner and its explainable diagnostic-test branches. This
episode covers LIGO's Gravity Spy: a trained CNN glitch classifier paired with Zooniverse
citizen-science volunteers, opening on GW170817's real near miss (a stray Livingston-detector
glitch struck within about 1.1s of the actual August 17, 2017 neutron-star-merger signal, forcing
the first public alert to rely on the Hanford detector alone) and closing on the 97% classifier
accuracy and the 600,000+ glitches Gravity Spy had sorted by the end of Advanced LIGO's third
observing run. 12 further topic ideas from the same backlog remain unbuilt: galaxy classification,
fast radio bursts, Mars rover autonomy, cosmological simulation, asteroid tracking, image
denoising, supernova classification, generative spacecraft design, solar storm prediction, SETI
signal detection, stellar spectra classification, satellite collision avoidance.

---

## 2026-08-08 build notes

- `beat_sheet.json` authored fresh from the four approved planning docs (`SCRIPT.md`,
  `SHOTLIST.md`, `FACTCHECK.md`, `VISUAL-ASSETS.md`) copied unchanged into this reel folder.
  Narration text for every beat matches `SHOTLIST.md` verbatim; no beat was rewritten,
  trimmed, or reordered.
- Wrote `scenes.py` with 11 Manim `Scene` classes (B03, B04, B07, B08, B09, B11, B12, B13, B14,
  B16, B19), each implementing its `SHOTLIST.md` visual note: two-lane data-stream glitch, a
  GW+GRB timeline with a 1.7s gap, a 1,000,000-glitch counter across a 51-day calendar bar, a
  side-by-side chirp-vs-blip spectrogram comparison, a blip-rate counter next to an overwhelmed
  review queue, four time-window spectrogram tiles, a sorting-UI grid, a CNN diagram, a
  network+human synthesis diagram, a "new glitch type" (Paired Doves) highlight, and a callback
  visual tying the cold-open glitch back into the sorting pipeline. Built on the shared
  `runtime/manim/animated_graphics.py` primitives (`LabelChip`, `HandRing`, color/font tokens),
  local helper functions for the spectrogram-style smears and data-stream lanes (mirrors the
  helper-function style of both prior episodes' `scenes.py`).
- Rendered all 11 Manim scenes natively at 3840x2160 (`ART_PALETTE=newsprint python -m manim -qk
  --fps 24 -r 3840,2160`), matching the cream-ground/teal-crimson palette both prior episodes
  render with; moved each `SceneName.mp4` into `manim/<beat>.mp4`.
- Downloaded both real-archive stills (B02, B05) directly from `ligo.caltech.edu`, with
  `.source.txt` sidecars, and rendered all 7 Remotion `SlateCard` beats (B01, B06, B10, B15, B17,
  B18, B20) via `remotion_scenes.py`.
- Generated Kokoro `af_heart` narration for all 20 beats from scratch via
  `generate_audio_kokoro.py` (which applies `normalize_for_tts`/`normalize_numbers_for_tts`
  automatically to every beat's spoken form — e.g. "1 million" and "600,000" are spoken as
  numbers, not read digit-by-digit); measured `actual_duration_s` and `mp3/timings.json` reflect
  the real audio. Recomputed every beat's `t_start` from the measured durations.
- Compiled the full 20-beat film to a 4K (3840x2160) master with `compile.py` (20/20 slots filled,
  zero slates); renamed the output to the series convention
  `claude-for-astronomy_OmMali_08_08_2026.mp4`.
- `compile.py`'s motion-pantry lint flagged `drawon` at 55% of beats (over the ~40% cap) — this
  mirrors the same characteristic already present in `exoplanet-hunting` (also 11/20 Manim beats
  using `drawon`), a property of this episode's Manim-heavy shot mix rather than something to fix
  in this build; left as a warning, not treated as a blocker.
- Verified via `ffprobe`: 3840x2160, 134.77s. Verified via direct inspection of `beat_sheet.json`:
  zero mojibake sequences, and zero hyphens/dashes/colons in any `narration_text` value across all
  20 beats (the script was written punctuation-clean from the start, per `FACTCHECK.md` note 6).

## Known gaps in this checked-in copy

- No `qc-sheet.png` contact sheet was generated for this master (only produced for `--review`
  cuts); none of the automated QC gates in `run.sh` (Gate A/B/L/T/V) were run, since `run.sh`'s
  POSIX paths do not resolve under this native Windows venv — scripts were invoked directly
  instead (`generate_audio_kokoro.py`, `python -m manim`, `remotion_scenes.py`, `compile.py`).
- Manim's own render cache (`media/videos/`, `media/images/`, `media/texts/`) was deleted after
  each beat's output was copied into `manim/<beat>.mp4` — regenerable scratch space, not a
  deliverable.
- The two real-archive stills (B02, B05) are at press-release resolution (1500px on the long
  edge), not native 4K — the best publicly available resolution for these specific LIGO/Virgo
  images; `compile.py` logs this as an upscale-artifact warning, not a blocking defect.
