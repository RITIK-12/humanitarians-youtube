# Ep. 03 — Gravitational Wave Detection — Beat Breakdown

Third episode of the "AI in Astronomy & Space Science" series (see `weekly_stem_videos/ideas.md`,
topic 03). Every claim below is sourced in `FACTCHECK.md`. Beat 1 is the presenter
self-introduction; beat 2 is the cold-open hook, matching the now-established opening order used by
Ep.01 and Ep.02 (intro card first, then the substantive hook).

All narration below is written with no hyphens, dashes, or colons, per the standing note that this
punctuation caused real listening-comprehension problems in earlier episodes' narration.

| # | VO (beat) | Words | Shot type / source | Notes |
|---|-----------|-------|---------------------|-------|
| 1 | Hi, my name is Om Mali, and this video is about how LIGO trained an AI to spot glitches that look just like a real gravitational wave. | 27 | Remotion | Presenter self-introduction / executive-summary card. WELCOME eyebrow, "Hi, my name is Om Mali" headline, matching series convention. Not a factual claim beat, see FACTCHECK.md. |
| 2 | In 2017, LIGO caught a real neutron star merger. A stray instrument glitch hit the Livingston detector at almost the same instant. | 22 | Real archive imagery | COLD OPEN. LIGO Livingston aerial photo (Caltech/MIT/LIGO Lab) establishes the real site named in the narration; see VISUAL-ASSETS. |
| 3 | The glitch blocked Livingston's data from the automated search, so the first alert relied on just one detector. | 18 | Manim | Two parallel data-stream lanes (Hanford, Livingston); the Livingston lane greys out at the glitch moment, only the Hanford lane continues to the alert icon. |
| 4 | The same merger produced a gamma ray burst, detected just 1.7 seconds later. Astronomers had to move fast. | 18 | Manim | Timeline animation: one spike (gravitational wave), a second spike 1.7s later (gamma ray burst), clock ticking. |
| 5 | More than seventy observatories on every continent raced to catch the fading afterglow before it disappeared. | 16 | Real archive imagery | LIGO/Virgo "GW+EM Observatories Map" — a real map of the actual global follow-up campaign; see VISUAL-ASSETS. |
| 6 | So how do you trust a gravitational wave signal when a noise glitch can look exactly the same? | 17 | Remotion | THE QUESTION title card. |
| 7 | In LIGO's very first observing run, instruments logged roughly 1 million noise glitches in just 51 days. | 17 | Manim | Counter animation climbing toward 1,000,000 across a short calendar bar (51 days marked). |
| 8 | Real signals are rare by comparison. One glitch type, called a blip, mimics a black hole merger's shape. | 18 | Manim | Side-by-side spectrogram shapes: a real chirp signal next to a blip glitch, visually near-identical. |
| 9 | Blips alone show up about twice an hour in the data. Sorting those by hand never scaled. | 16 | Manim | Ticking blip-occurrence counter next to a small, overwhelmed human-icon vetting queue. |
| 10 | In 2016, LIGO launched Gravity Spy, a project pairing a neural network with thousands of citizen scientists. | 17 | Remotion | THE TURN name/project card, text only. |
| 11 | Each glitch becomes a picture, a spectrogram, shown at four different time windows at once. | 15 | Manim | One glitch event rendered as four side-by-side spectrogram tiles at different time scales (roughly 0.25s, 0.5s, 1s, 2s). |
| 12 | Volunteers sort those pictures into named shapes, like Blip, Koi Fish, or Scattered Light. | 14 | Manim | Sorting-UI style grid: glitch spectrogram tiles dragging into labeled bins. |
| 13 | A convolutional neural network trains on those same labeled pictures, learning to sort new glitches instantly. | 15 | Manim | Network diagram ingesting the labeled spectrogram tiles, outputting a class label. |
| 14 | The two work together. The network sorts the bulk automatically, and humans step in for the hardest cases. | 18 | Manim | Synthesis diagram: network handles a wide automatic stream, a narrow branch of ambiguous cases routes to a human icon. |
| 15 | Trained this way, the classifier sorts glitches into the correct shape about 97 percent of the time. | 17 | Remotion | Stat overlay: 97% accuracy. |
| 16 | Volunteers even spotted a brand new glitch shape on their own, nicknamed Paired Doves. | 14 | Manim | Highlight one new, previously unlabeled tile among the sorted grid, tagged "new." |
| 17 | That discovery sent LIGO scientists looking for the glitch's cause inside the detector. | 13 | Remotion | Text card, simple. |
| 18 | By the third observing run, the system had sorted well over 600,000 labeled glitches across both detectors. | 17 | Remotion | Stat overlay: 600,000+ glitches classified. |
| 19 | That same challenge, an instrument glitch tangled up with real data, is exactly the pattern Gravity Spy is built to catch at scale. | 23 | Manim | Callback visual: the cold-open glitch/signal overlap from beat 2/3, now shown flowing into the sorting pipeline from beats 11 to 14. |
| 20 | A gravitational wave signal is only useful once scientists can trust it. That trust starts with knowing the noise by name. | 20 | Remotion | Closing title/text card. |

## Shot-type summary (20 beats)
- **Manim:** 11 beats (3, 4, 7, 8, 9, 11, 12, 13, 14, 16, 19)
- **Remotion:** 7 beats (1, 6, 10, 15, 17, 18, 20)
- **Generated image (Higgsfield, paid):** 0 beats
- **Real archive imagery:** 2 beats (2, 5 — both picked and sourced, see VISUAL-ASSETS.md)

Total VO: ~351 words. At a narration pace comparable to Ep.01/Ep.02's rendered Kokoro audio
(roughly 130–150 words/minute), this lands at approximately **2.3–2.7 minutes**, in line with the
series' ~2–2.5 min target (Ep.02's actual rendered runtime was 149.97s at 284-ish words, a similar
ratio).

## Approval status
- [ ] Beat order/pacing approved (intro first, cold open second, per the format lock-in for this
      build — mirrors the already-approved Ep.01/Ep.02 opening order)
- [ ] Shot-type assignments approved
- [x] **Higgsfield spend confirmed unnecessary** — every mechanism beat (light curves, spectrograms,
      network diagrams, stat overlays) is Manim-native or a Remotion text/stat card, same as both
      prior episodes; the only two beats needing a real photo are covered by free, credited archive
      imagery (see VISUAL-ASSETS.md)
- [ ] `FACTCHECK.md` claims reviewed and signed off
- [ ] Audio generation (Kokoro) — not started, this build is planning-only per instructions
