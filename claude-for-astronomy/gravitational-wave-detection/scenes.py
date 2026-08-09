"""scenes.py — Gravitational Wave Detection: Knowing the Noise by Name
(gravitational-wave-detection, 16:9, Ep.03 of "AI in Astronomy & Space Science")

One Scene per GRAPHIC beat with source='own': B03, B04, B07, B08, B09, B11,
B12, B13, B14, B16, B19 (11 beats). B01, B06, B10, B15, B17, B18, B20 are
Remotion CARD beats (SlateCard pattern, rendered by
runtime/scripts/remotion_scenes.py, not here). B02 and B05 are real-archive
STILL beats (LIGO/Virgo press photos in media/). See beat_sheet.json.

Color law: TEAL  = signal / real gravitational wave / confirmed detection.
           CRIMSON = noise / glitch / false-positive / impostor.
           SLATE = structure / neutral (human-review branch, axes, lanes).
           GOLD  = editor's-pen highlight wash only, never text.

Mirrors the helper-function style of claude-for-astronomy/exoplanet-hunting
/scenes.py (Ep.02) and ai-vs-the-data-deluge/scenes.py (Ep.01) for visual
consistency across the series — local helper functions built on top of the
shared runtime/manim/animated_graphics.py primitives (LabelChip, HandRing,
color/font tokens), never duplicating the shared library itself.
"""
import json, os, sys, pathlib

# Toolkit location: this reel lives at a standalone project path outside
# brutalist-art/reels/<slug>/ (a hard storage-location requirement for this
# build — brutalist-art is toolkit-only, never a storage location). Resolve
# robustly: ART_HOME env override > the old nested-reel guess (back-compat) >
# the known absolute toolkit path on this machine (same pattern used by
# exoplanet-hunting/scenes.py and ai-vs-the-data-deluge/scenes.py).
_candidates = []
if os.environ.get("ART_HOME"):
    _candidates.append(pathlib.Path(os.environ["ART_HOME"]) / "runtime" / "manim")
_candidates.append(pathlib.Path(__file__).resolve().parents[2] / "runtime" / "manim")
_candidates.append(pathlib.Path(r"E:\NEU\Jobs\Humanitarians_AI\brutalist-art\runtime\manim"))
_VOX_MANIM = next((p for p in _candidates if (p / "animated_graphics.py").exists()), _candidates[-1])
sys.path.insert(0, str(_VOX_MANIM))
from animated_graphics import *  # noqa: F401,F403
import numpy as np

_bs = os.path.join(os.path.dirname(os.path.abspath(__file__)), "beat_sheet.json")
try:
    _data = json.load(open(_bs, encoding="utf-8"))
    DUR = {b["beat_id"]: b.get("actual_duration_s", b.get("estimated_duration_s", 8.0))
           for b in _data["beats"]}
except Exception:
    DUR = {f"B{i:02d}": 7.0 for i in range(1, 21)}


# --------------------------------------------------------------- helpers

def _title(text, color=INK, size=22):
    t = Text(text, font=DISPLAY, color=color, font_size=size, weight=BOLD)
    t.to_edge(UP, buff=0.6)
    return t


def _smear(kind, color, center=(0, 0), w=1.6, h=1.6, n=26, seed=0, opacity=0.5):
    """A stylized time-frequency 'energy blob' — the vox-editorial stand-in
    for a real spectrogram tile. 'chirp' = a diagonal rising sweep (frequency
    climbs with time, the real-signal shape). 'blip' = a narrow, broadband
    vertical smear (short in time, wide in frequency — the impostor shape
    that a chirp and a blip can share, per FACTCHECK's blip-glitch note)."""
    rng = np.random.default_rng(seed)
    cx, cy = center
    group = VGroup()
    for i in range(n):
        tt = i / max(1, n - 1)
        if kind == "chirp":
            x = cx + (tt - 0.5) * w
            y = cy + (tt - 0.5) * h
        else:  # blip / broadband
            x = cx + rng.normal(0, w * 0.10)
            y = cy + (tt - 0.5) * h
        x += rng.normal(0, w * 0.05)
        y += rng.normal(0, h * 0.05)
        r = 0.045 + 0.03 * rng.random()
        d = Dot(radius=r, color=color)
        d.move_to(np.array([x, y, 0]))
        d.set_opacity(opacity * (0.5 + 0.5 * rng.random()))
        group.add(d)
    return group


def _tile_frame(w=1.7, h=1.5, color=SLATE):
    return RoundedRectangle(corner_radius=0.06, width=w, height=h,
                             stroke_color=color, stroke_width=1.6, fill_opacity=0.0)


def _data_blocks(n, y, color, x0=-3.1, x1=3.1, size=0.32):
    xs = np.linspace(x0, x1, n)
    blocks = VGroup()
    for x in xs:
        b = Square(side_length=size, color=color, stroke_width=0, fill_opacity=1)
        b.move_to(np.array([x, y, 0]))
        blocks.add(b)
    return blocks


def _count_label(vt, fmt="{:,}", **kw):
    return always_redraw(lambda: Text(fmt.format(int(round(vt.get_value()))),
                                       font=MONO, weight=BOLD, **kw))


# ============================================================== B03

class B03_DataStreams(Scene):
    """Two parallel data-stream lanes (Hanford, Livingston). The Livingston
    lane greys out at the glitch moment; only the Hanford lane continues to
    the alert."""
    def construct(self):
        total = DUR["B03"]
        title = _title("THE FIRST ALERT")
        n = 14
        hanford = _data_blocks(n, y=0.9, color=TEAL)
        livingston = _data_blocks(n, y=-0.7, color=TEAL)
        h_label = LabelChip("HANFORD", accent=SLATE, size=16).next_to(hanford, LEFT, buff=0.35)
        l_label = LabelChip("LIVINGSTON", accent=SLATE, size=16).next_to(livingston, LEFT, buff=0.35)

        glitch_idx = 9
        glitch_mark = livingston[glitch_idx]
        ring = HandRing(around=glitch_mark, color=CRIMSON)
        glitch_tag = Text("GLITCH", font=SERIF, color=CRIMSON, font_size=18)
        glitch_tag.next_to(glitch_mark, DOWN, buff=0.35)

        alert = LabelChip("ALERT", accent=TEAL, size=18).next_to(hanford, RIGHT, buff=0.3)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(h_label), FadeIn(l_label), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(b) for b in hanford], lag_ratio=0.05),
                   LaggedStart(*[FadeIn(b) for b in livingston], lag_ratio=0.05),
                   run_time=max(1.4, total * 0.32))
        self.play(Create(ring), FadeIn(glitch_tag), run_time=0.7)
        self.play(*[livingston[i].animate.set_color(SLATE).set_opacity(0.3)
                    for i in range(glitch_idx, n)],
                   run_time=max(1.0, total * 0.22))
        self.play(FadeIn(alert, scale=1.2), run_time=0.6)
        used = 0.5 + 0.4 + max(1.4, total * 0.32) + 0.7 + max(1.0, total * 0.22) + 0.6
        self.wait(max(0.3, total - used))


# ============================================================== B04

class B04_TimelineGap(Scene):
    """Timeline: one spike (gravitational wave), a second spike 1.7s later
    (gamma ray burst), clock ticking between them."""
    def construct(self):
        total = DUR["B04"]
        title = _title("1.7 SECONDS LATER")
        axis = Line(LEFT * 4.2, RIGHT * 4.2, color=SLATE, stroke_width=2).shift(DOWN * 0.6)

        gw_x = -2.2
        gw_spike = Line(np.array([gw_x, -0.6, 0]), np.array([gw_x, 1.3, 0]), color=TEAL, stroke_width=5)
        gw_label = Text("GRAVITATIONAL WAVE", font=SERIF, color=TEAL, font_size=16)
        gw_label.next_to(gw_spike, UP, buff=0.15)

        grb_x = 1.4
        grb_spike = Line(np.array([grb_x, -0.6, 0]), np.array([grb_x, 0.95, 0]), color=INK, stroke_width=5)
        grb_label = Text("GAMMA RAY BURST", font=SERIF, color=INK, font_size=16)
        grb_label.next_to(grb_spike, UP, buff=0.15)

        clock = Circle(radius=0.32, color=SLATE, stroke_width=2).move_to(np.array([gw_x, -1.6, 0]))
        hand = Line(clock.get_center(), clock.get_center() + UP * 0.24, color=SLATE, stroke_width=2.5)

        bracket = Brace(Line(np.array([gw_x, -1.05, 0]), np.array([grb_x, -1.05, 0])), DOWN, color=SLATE)
        gap_label = Text("1.7 s", font=MONO, color=CRIMSON, font_size=22, weight=BOLD)
        gap_label.next_to(bracket, DOWN, buff=0.12)

        self.play(FadeIn(title), Create(axis), run_time=0.6)
        self.play(GrowFromEdge(gw_spike, DOWN), FadeIn(gw_label), FadeIn(clock), FadeIn(hand),
                   run_time=max(1.2, total * 0.24))
        self.play(Rotate(hand, angle=-2.6, about_point=clock.get_center()),
                   hand.animate.move_to(np.array([grb_x, -1.6, 0]) + UP * 0.0),
                   run_time=max(1.0, total * 0.2))
        self.play(GrowFromEdge(grb_spike, DOWN), FadeIn(grb_label), run_time=max(1.0, total * 0.22))
        self.play(Create(bracket), FadeIn(gap_label), run_time=0.7)
        used = 0.6 + max(1.2, total * 0.24) + max(1.0, total * 0.2) + max(1.0, total * 0.22) + 0.7
        self.wait(max(0.3, total - used))


# ============================================================== B07

class B07_MillionGlitches(Scene):
    """Counter climbing toward 1,000,000 across a short calendar bar marking
    51 days — LIGO's first observing run (O1)."""
    def construct(self):
        total = DUR["B07"]
        title = _title("O1: THE FIRST OBSERVING RUN")

        bar = Rectangle(width=7.2, height=0.5, stroke_color=SLATE, stroke_width=1.6,
                         fill_opacity=0).shift(UP * 1.5)
        ticks = VGroup(*[
            Line(np.array([x, 1.25, 0]), np.array([x, 1.75, 0]), color=SLATE, stroke_width=1.2)
            for x in np.linspace(-3.55, 3.55, 51)
        ])
        cal_label = Text("51 DAYS", font=SERIF, color=SLATE, font_size=18)
        cal_label.next_to(bar, UP, buff=0.2)

        vt = ValueTracker(0)
        counter = _count_label(vt, color=CRIMSON, font_size=72).move_to(DOWN * 0.6)
        sub = Text("NOISE GLITCHES LOGGED", font=SERIF, color=INK, font_size=20)
        sub.next_to(counter, DOWN, buff=0.35)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(bar), FadeIn(cal_label), run_time=0.6)
        self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.02), run_time=max(1.0, total * 0.2))
        self.play(FadeIn(counter), FadeIn(sub), run_time=0.4)
        self.play(vt.animate.set_value(1_000_000), run_time=max(2.0, total * 0.45), rate_func=rate_functions.ease_out_expo)
        used = 0.5 + 0.6 + max(1.0, total * 0.2) + 0.4 + max(2.0, total * 0.45)
        self.wait(max(0.3, total - used))


# ============================================================== B08

class B08_ChirpVsBlip(Scene):
    """Side-by-side spectrogram shapes: a real chirp signal next to a blip
    glitch, visually near-identical — the impostor problem."""
    def construct(self):
        total = DUR["B08"]
        title = _title("SAME SHAPE, DIFFERENT SOURCE")

        left = _tile_frame().move_to(LEFT * 2.4)
        right = _tile_frame().move_to(RIGHT * 2.4)
        left_smear = _smear("blip", TEAL, center=(-2.4, 0), w=1.1, h=1.1, seed=3)
        right_smear = _smear("blip", CRIMSON, center=(2.4, 0), w=1.1, h=1.1, seed=4)
        left_label = LabelChip("REAL CHIRP", accent=TEAL, size=16).next_to(left, DOWN, buff=0.3)
        right_label = LabelChip("BLIP GLITCH", accent=CRIMSON, size=16).next_to(right, DOWN, buff=0.3)
        q = Text("close enough to fool a simple check", font=SERIF, color=INK, font_size=18)
        q.to_edge(DOWN, buff=0.55)

        self.play(FadeIn(title), run_time=0.5)
        self.play(Create(left), Create(right), run_time=max(1.0, total * 0.2))
        self.play(FadeIn(left_smear), FadeIn(right_smear), run_time=max(1.4, total * 0.28))
        self.play(FadeIn(left_label), FadeIn(right_label), run_time=0.5)
        self.play(FadeIn(q), run_time=0.5)
        used = 0.5 + max(1.0, total * 0.2) + max(1.4, total * 0.28) + 0.5 + 0.5
        self.wait(max(0.3, total - used))


# ============================================================== B09

class B09_BlipQueue(Scene):
    """Ticking blip-occurrence counter next to a small, overwhelmed
    human-icon vetting queue."""
    def construct(self):
        total = DUR["B09"]
        title = _title("SORTING BY HAND NEVER SCALED")

        vt = ValueTracker(0)
        counter = _count_label(vt, fmt="{:d}", color=CRIMSON, font_size=54).move_to(LEFT * 2.6 + UP * 0.3)
        counter_label = Text("BLIPS / HOUR", font=SERIF, color=INK, font_size=16)
        counter_label.next_to(counter, DOWN, buff=0.3)

        reviewers = VGroup(*[
            Dot(radius=0.14, color=SLATE).move_to(np.array([2.0 + 0.5 * i, 1.1, 0])) for i in range(4)
        ])
        rev_label = Text("REVIEWERS", font=SERIF, color=SLATE, font_size=15).next_to(reviewers, UP, buff=0.15)

        queue = VGroup(*[
            Square(side_length=0.26, color=CRIMSON, fill_opacity=1, stroke_width=0)
            .move_to(np.array([1.4 + 0.32 * (i % 8), -0.5 - 0.32 * (i // 8), 0]))
            for i in range(24)
        ])
        overflow = Text("OVERWHELMED", font=DISPLAY, color=CRIMSON, font_size=20, weight=BOLD)
        overflow.next_to(queue, DOWN, buff=0.3)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(counter), FadeIn(counter_label), run_time=0.5)
        self.play(vt.animate.set_value(2), run_time=max(1.2, total * 0.22), rate_func=linear)
        self.play(FadeIn(reviewers), FadeIn(rev_label), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(q) for q in queue], lag_ratio=0.04), run_time=max(1.4, total * 0.28))
        self.play(FadeIn(overflow), run_time=0.5)
        used = 0.5 + 0.5 + max(1.2, total * 0.22) + 0.5 + max(1.4, total * 0.28) + 0.5
        self.wait(max(0.3, total - used))


# ============================================================== B11

class B11_FourWindows(Scene):
    """One glitch event rendered as four side-by-side spectrogram tiles at
    different time scales."""
    def construct(self):
        total = DUR["B11"]
        title = _title("FOUR WINDOWS, ONE GLITCH")

        labels = ["0.25 s", "0.5 s", "1 s", "2 s"]
        xs = [-4.5, -1.5, 1.5, 4.5]
        tiles = VGroup()
        smears = VGroup()
        caps = VGroup()
        for x, lab, sc in zip(xs, labels, (0.6, 0.8, 1.0, 1.3)):
            fr = _tile_frame(w=2.4, h=2.0, color=SLATE).move_to(np.array([x, 0.2, 0]))
            sm = _smear("blip", CRIMSON, center=(x, 0.2), w=1.2 * sc, h=1.5 * sc, seed=int(abs(x) * 10) + 5)
            cap = Text(lab, font=MONO, color=SLATE, font_size=18)
            cap.next_to(fr, DOWN, buff=0.25)
            tiles.add(fr); smears.add(sm); caps.add(cap)

        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[Create(t) for t in tiles], lag_ratio=0.15), run_time=max(1.4, total * 0.32))
        self.play(LaggedStart(*[FadeIn(s) for s in smears], lag_ratio=0.15), run_time=max(1.2, total * 0.28))
        self.play(LaggedStart(*[FadeIn(c) for c in caps], lag_ratio=0.15), run_time=0.7)
        used = 0.5 + max(1.4, total * 0.32) + max(1.2, total * 0.28) + 0.7
        self.wait(max(0.3, total - used))


# ============================================================== B12

class B12_SortingGrid(Scene):
    """Sorting-UI style grid: glitch spectrogram tiles dragging into labeled
    bins."""
    def construct(self):
        total = DUR["B12"]
        title = _title("SORT BY SHAPE")

        kinds = [("blip", CRIMSON, 5), ("chirp", TEAL, 6), ("blip", SLATE, 7)]
        srcs = VGroup()
        for i, (kind, color, seed) in enumerate(kinds):
            fr = _tile_frame(w=1.3, h=1.1).move_to(np.array([-2.6 + 2.6 * i, 1.6, 0]))
            sm = _smear(kind, color, center=(-2.6 + 2.6 * i, 1.6), w=0.7, h=0.7, seed=seed, n=14)
            srcs.add(VGroup(fr, sm))

        bin_names = ["BLIP", "KOI FISH", "SCATTERED LIGHT"]
        bins = VGroup()
        for i, name in enumerate(bin_names):
            chip = LabelChip(name, accent=SLATE, size=15).move_to(np.array([-2.6 + 2.6 * i, -1.6, 0]))
            box = _tile_frame(w=1.5, h=1.0, color=SLATE).move_to(chip.get_center())
            bins.add(VGroup(box, chip))

        arrows = VGroup(*[
            Arrow(srcs[i].get_bottom(), bins[i].get_top(), buff=0.15, color=SLATE, stroke_width=2.5)
            for i in range(3)
        ])

        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(s) for s in srcs], lag_ratio=0.2), run_time=max(1.2, total * 0.26))
        self.play(LaggedStart(*[FadeIn(b) for b in bins], lag_ratio=0.2), run_time=max(1.0, total * 0.22))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), run_time=max(1.2, total * 0.26))
        used = 0.5 + max(1.2, total * 0.26) + max(1.0, total * 0.22) + max(1.2, total * 0.26)
        self.wait(max(0.3, total - used))


# ============================================================== B13

class B13_CNNDiagram(Scene):
    """Network diagram ingesting the labeled spectrogram tiles, outputting a
    class label."""
    def construct(self):
        total = DUR["B13"]
        title = _title("THE NETWORK LEARNS")

        tiles = VGroup(*[
            _tile_frame(w=0.9, h=0.8).move_to(np.array([-4.6, 1.2 - 1.2 * i, 0])) for i in range(3)
        ])
        smears = VGroup(*[
            _smear("blip", CRIMSON, center=(-4.6, 1.2 - 1.2 * i), w=0.5, h=0.5, seed=10 + i, n=10)
            for i in range(3)
        ])

        layers = VGroup(*[
            Rectangle(width=0.5, height=2.2 - 0.4 * i, color=SLATE, stroke_width=1.6, fill_opacity=0.05)
            .move_to(np.array([-1.6 + 1.1 * i, 0, 0]))
            for i in range(4)
        ])
        net_label = Text("CNN", font=DISPLAY, color=INK, font_size=20, weight=BOLD)
        net_label.next_to(layers, UP, buff=0.3)

        in_arrows = VGroup(*[
            Arrow(t.get_right(), layers[0].get_left(), buff=0.1, color=SLATE, stroke_width=2)
            for t in tiles
        ])
        out_arrow = Arrow(layers[-1].get_right(), RIGHT * 4.6, buff=0.1, color=TEAL, stroke_width=3)
        out_chip = LabelChip("BLIP", accent=TEAL, size=18).next_to(out_arrow, RIGHT, buff=0.15)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(tiles), FadeIn(smears), run_time=max(1.0, total * 0.2))
        self.play(LaggedStart(*[GrowArrow(a) for a in in_arrows], lag_ratio=0.2),
                   FadeIn(layers), FadeIn(net_label), run_time=max(1.4, total * 0.3))
        self.play(GrowArrow(out_arrow), FadeIn(out_chip), run_time=max(1.0, total * 0.22))
        used = 0.5 + max(1.0, total * 0.2) + max(1.4, total * 0.3) + max(1.0, total * 0.22)
        self.wait(max(0.3, total - used))


# ============================================================== B14

class B14_Synthesis(Scene):
    """Synthesis: the network handles a wide automatic stream, a narrow
    branch of ambiguous cases routes to a human icon."""
    def construct(self):
        total = DUR["B14"]
        title = _title("MACHINE, THEN HUMAN")

        stream = _data_blocks(10, y=1.4, color=SLATE, x0=-4.4, x1=-1.2, size=0.28)
        net_box = Rectangle(width=1.3, height=1.3, color=INK, stroke_width=2, fill_opacity=0.04).move_to(LEFT * 0.2 + UP * 0.4)
        net_label = Text("NETWORK", font=SERIF, color=INK, font_size=16).move_to(net_box)

        auto_arrow = Arrow(net_box.get_right(), RIGHT * 4.2 + UP * 1.3, buff=0.1, color=TEAL, stroke_width=3)
        auto_chip = LabelChip("AUTOMATIC", accent=TEAL, size=16).next_to(auto_arrow.get_end(), RIGHT, buff=0.1)

        hard_arrow = Arrow(net_box.get_bottom(), RIGHT * 2.0 + DOWN * 1.7, buff=0.1, color=SLATE, stroke_width=2.5)
        human = Dot(radius=0.22, color=SLATE).move_to(RIGHT * 2.8 + DOWN * 1.7)
        human_label = Text("HARD CASES", font=SERIF, color=SLATE, font_size=16).next_to(human, DOWN, buff=0.2)
        ring = HandRing(around=hard_arrow, color=CRIMSON, wobble=0.03)

        in_arrow = Arrow(stream.get_right(), net_box.get_left(), buff=0.1, color=SLATE, stroke_width=2.5)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(stream), run_time=max(1.0, total * 0.2))
        self.play(GrowArrow(in_arrow), Create(net_box), FadeIn(net_label), run_time=max(1.0, total * 0.2))
        self.play(GrowArrow(auto_arrow), FadeIn(auto_chip), run_time=0.7)
        self.play(GrowArrow(hard_arrow), FadeIn(human), FadeIn(human_label), run_time=0.7)
        used = 0.5 + max(1.0, total * 0.2) + max(1.0, total * 0.2) + 0.7 + 0.7
        self.wait(max(0.3, total - used))


# ============================================================== B16

class B16_NewGlitchType(Scene):
    """Highlight one new, previously unlabeled tile among the sorted grid,
    tagged 'new' — the Paired Doves discovery."""
    def construct(self):
        total = DUR["B16"]
        title = _title("A SHAPE NOBODY HAD NAMED YET")

        kinds = [("blip", SLATE, 20), ("chirp", TEAL, 21), ("blip", SLATE, 22), ("blip", SLATE, 23)]
        tiles = VGroup()
        for i, (kind, color, seed) in enumerate(kinds):
            fr = _tile_frame(w=1.3, h=1.2).move_to(np.array([-3.9 + 2.6 * i, 0.4, 0]))
            sm = _smear(kind, color, center=(-3.9 + 2.6 * i, 0.4), w=0.7, h=0.7, seed=seed, n=14)
            tiles.add(VGroup(fr, sm))

        odd_center = (-3.9 + 2.6 * 2, 0.4)
        odd_fr = tiles[2][0]
        odd_smear_a = _smear("blip", GOLD, center=(odd_center[0] - 0.18, odd_center[1]), w=0.35, h=0.35, seed=31, n=10, opacity=0.7)
        odd_smear_b = _smear("blip", GOLD, center=(odd_center[0] + 0.18, odd_center[1]), w=0.35, h=0.35, seed=32, n=10, opacity=0.7)

        ring = HandRing(around=odd_fr, color=CRIMSON)
        tag = LabelChip("NEW", accent=CRIMSON, size=16).next_to(odd_fr, DOWN, buff=0.35)
        name = Text('"Paired Doves"', font=SERIF, color=INK, font_size=18, slant=ITALIC)
        name.next_to(tag, DOWN, buff=0.25)

        self.play(FadeIn(title), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(t) for t in tiles], lag_ratio=0.2), run_time=max(1.4, total * 0.3))
        self.play(FadeIn(odd_smear_a), FadeIn(odd_smear_b), run_time=0.6)
        self.play(Create(ring), run_time=0.6)
        self.play(FadeIn(tag), FadeIn(name), run_time=0.7)
        used = 0.5 + max(1.4, total * 0.3) + 0.6 + 0.6 + 0.7
        self.wait(max(0.3, total - used))


# ============================================================== B19

class B19_Callback(Scene):
    """Callback: the cold-open glitch/signal overlap now flows into the
    sorting pipeline — the same pattern, caught at scale."""
    def construct(self):
        total = DUR["B19"]
        title = _title("THE SAME PATTERN, AT SCALE")

        # left: miniature recreation of B03's glitch-blocks-Livingston moment
        mini_hanford = _data_blocks(6, y=1.1, color=TEAL, x0=-6.2, x1=-4.4, size=0.22)
        mini_livingston = _data_blocks(6, y=0.5, color=SLATE, x0=-6.2, x1=-4.4, size=0.22)
        ring = HandRing(around=mini_livingston[3], color=CRIMSON, wobble=0.04)
        cold_open_label = Text("2017: THE NEAR MISS", font=SERIF, color=SLATE, font_size=15)
        cold_open_label.next_to(VGroup(mini_hanford, mini_livingston), DOWN, buff=0.35)

        arrow = Arrow(LEFT * 3.7, LEFT * 1.4, buff=0.1, color=SLATE, stroke_width=3)

        # right: miniature sorting pipeline (tile -> network -> bin)
        tile = _tile_frame(w=1.0, h=0.9).move_to(np.array([0.0, 0.5, 0]))
        smear = _smear("blip", CRIMSON, center=(0.0, 0.5), w=0.55, h=0.55, seed=9, n=12)
        net_box = Rectangle(width=1.0, height=1.0, color=INK, stroke_width=2, fill_opacity=0.04).move_to(np.array([2.2, 0.5, 0]))
        net_label = Text("NETWORK", font=SERIF, color=INK, font_size=14).move_to(net_box)
        out_chip = LabelChip("CAUGHT", accent=TEAL, size=16).move_to(np.array([4.6, 0.5, 0]))

        a1 = Arrow(tile.get_right(), net_box.get_left(), buff=0.1, color=SLATE, stroke_width=2.5)
        a2 = Arrow(net_box.get_right(), out_chip.get_left(), buff=0.15, color=TEAL, stroke_width=2.5)

        pipeline_label = Text("GRAVITY SPY, EVERY TIME", font=SERIF, color=INK, font_size=15)
        pipeline_label.next_to(VGroup(tile, net_box, out_chip), DOWN, buff=0.4)

        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(mini_hanford), FadeIn(mini_livingston), run_time=max(1.0, total * 0.18))
        self.play(Create(ring), FadeIn(cold_open_label), run_time=0.7)
        self.play(GrowArrow(arrow), run_time=0.6)
        self.play(FadeIn(tile), FadeIn(smear), run_time=max(0.8, total * 0.14))
        self.play(GrowArrow(a1), FadeIn(net_box), FadeIn(net_label), run_time=max(0.9, total * 0.16))
        self.play(GrowArrow(a2), FadeIn(out_chip), FadeIn(pipeline_label), run_time=max(1.0, total * 0.18))
        used = (0.5 + max(1.0, total * 0.18) + 0.7 + 0.6 + max(0.8, total * 0.14)
                + max(0.9, total * 0.16) + max(1.0, total * 0.18))
        self.wait(max(0.3, total - used))
