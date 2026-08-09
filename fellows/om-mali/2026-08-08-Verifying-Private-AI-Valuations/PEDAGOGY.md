# PEDAGOGY — verifying-private-ai-valuations
*Verifying Private AI Valuations — Week 1 progress update*

---

## Act structure audit

| Beat | Act | Check |
|------|-----|-------|
| B00 | EXECUTIVE SUMMARY | Personal intro ("Hi, I'm Om Mali...") stating who is presenting and the three things the video covers, opening the video — matches the convention established in Building-Buzz-Tracker_Dashboard and Creating-Signal-Endpoint ✓ |
| B01 | COLD OPEN | States the mechanism the whole project rests on (funds must disclose private holdings with a value and a share count; divide for a price) before any of week 1's work is named ✓ |
| B02 | EVIDENCE | Concrete claim shown against a real figure: six named managers, one price, then a repricing — every number traceable to a filing accession ✓ |
| B03 | DEFECT | Two distinct failures in the author's own plan, each with its cause and its consequence, then the design change that followed ✓ |
| B04 | OUTPUT | What actually exists at end of week: a verified match count and a frozen universe, including what was *removed* and why ✓ |
| B05 | CLOSE | Short forward statement, no victory lap, no feature-count recap ✓ |

Act order: EXECUTIVE SUMMARY → COLD OPEN → EVIDENCE → DEFECT → OUTPUT → CLOSE ✓

This is a first-week feasibility cut, not a mechanism walkthrough. There is deliberately no
architecture beat: nothing has been built yet, and a diagram of an unbuilt pipeline would be the
exact kind of overclaiming this series avoids.

---

## Cold open check

- B00 states who is presenting and the three things covered, before anything else ✓
- B01 gives the load-bearing mechanism in plain language before any jargon (no "N-PORT",
  no "Level 3", no "restricted security" until the figures carry them) ✓
- The three things B00 promises map 1:1 onto B02 (verified by hand), B03 (two defects),
  B04 (the frozen universe) ✓

---

## Utility-framing lint

Narration scanned for forbidden phrases:
- "is critical for" — NOT PRESENT ✓
- "important to understand" — NOT PRESENT ✓
- "we'll cover" — NOT PRESENT ✓
- "in this video" — NOT PRESENT ✓

Style: narration written dash-free per the author's confirmed preference ✓

---

## Honesty check (the core of this cut)

- **B03 is the author's own plan being wrong, narrated as such.** The defect is not attributed
  to the data, the SEC, or a tool. "My plan had a filter" ✓
- **The word "silently" is doing real work in B03** and is accurate: the filter produced no
  error, which is exactly why it would have survived into Week 8 ✓
- **B04 names what was removed, not only what was kept.** Cohere is the most interesting fact in
  the beat and it is a subtraction ✓
- **No claim of novelty.** The narration never says this data is undiscovered or that the
  approach is new. That restraint matches `plan.md`'s own positioning section ✓
- **No trading claim.** Nothing in the narration implies the signal is timely or actionable ✓

---

## What this cut deliberately does not say

- It does not state a valuation for any company. The project cannot derive one, and saying a
  price per share is not the same as saying what a company is worth.
- It does not claim the pipeline works. Nothing has been ingested into a database yet.
- It does not present the ~500x reduction in B03 as a performance win. It is the consequence of
  fixing a mistake, and the narration frames it that way.

---

## Length law

Estimated total: ~144s (six beats: 20+27+31+36+22+8), word-count estimates only. **No audio has
been generated**, so no actual durations exist yet. Expect the total to come in shorter, as it
did on both prior cuts, where actual audio ran roughly 15 to 25 percent under estimate.

The source narration script was written to a 2:00 target; B00 is additive to that script, which
accounts for most of the difference.

---

## Source fidelity

All three pantry stills were generated from SVG sources written against the Mycroft repo's
`brutalist/DESIGN.md` (palette tokens, EB Garamond titles, sentence case), then rendered and
checked with the repo's own two-pass figure QA. The layout audit returned **zero flags** for all
three after two collisions were fixed (text sitting on a connector line in B02; a label overlap
in B04).

Every number spoken in the narration appears in `docs/feasibility.md` in the Mycroft repo and is
traceable to either a named filing accession or a reproducible query against the public 2026 Q2
SEC bulk data set. See `FACTCHECK.md` — unusually for this series, most claims here are
externally checkable rather than author-asserted.

---

VERDICT: PASS

Resolved 2026-08-08, author decisions given directly (not a bypass):
1. Narration confirmed by the author to proceed as written (personal intro, dash-free style,
   B00/B01 restructuring all accepted as-is).
2. FACTCHECK row 15 ("about five hundred times") corrected to "about six hundred times" per
   author decision, matching the real ~606x ratio.
3. FACTCHECK row 6 ("Identical, to the cent") kept as-is per author decision — defensible since
   all four figures round to $259.14, even though full precision differs.

Still open, not blocking this build but blocking publication:
- The other 17 FACTCHECK.md rows still need the author's own check mark against the underlying
  SEC filings/scripts (most are EXTERNALLY VERIFIABLE or REPRODUCIBLE, not just author-asserted).
- The SVG sources for the three stills were lost from the Mycroft repo working tree during the
  session that produced them (see `FACTCHECK.md`, note at the end). The PNGs in `pantry/` are
  intact and are the only surviving copies. Regenerate the sources before any figure edit.
