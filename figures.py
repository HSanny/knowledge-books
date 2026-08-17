#!/usr/bin/env python3
"""
Deterministic, theme-aware SVG figure generation for the handbook.

Every figure is a pure function of no arguments returning an SVG string, and is
registered in FIGURES by name. Nodes reference them from Markdown:

    ```figure
    name: sig-step
    caption: What a step change looks like, and what it does not look like.
    ```

Design rules:
  * No randomness at build time -- noise comes from a seeded LCG, so the same
    content always produces byte-identical output and git diffs stay clean.
  * No hard-coded colours. Everything uses CSS custom properties (--fig-*), so
    figures follow light/dark theme automatically.
  * viewBox only, never fixed pixel width, so figures scale to the column.

To add a figure: write a function, then add it to FIGURES at the bottom.
"""

import math

# --------------------------------------------------------------------------- primitives


def noise(n: int, seed: int, scale: float = 1.0) -> list[float]:
    """Deterministic pseudo-random sequence in roughly [-scale/2, +scale/2]."""
    s = seed * 2654435761 % 2147483647 or 12345
    out = []
    for _ in range(n):
        s = (1103515245 * s + 12345) % 2147483648
        out.append((s / 2147483648.0 - 0.5) * scale)
    return out


def smooth(vals: list[float], k: int = 3) -> list[float]:
    """Simple moving average, used to make noise look like a physical process."""
    out = []
    for i in range(len(vals)):
        lo, hi = max(0, i - k), min(len(vals), i + k + 1)
        out.append(sum(vals[lo:hi]) / (hi - lo))
    return out


class Fig:
    """A figure canvas with one or more stacked panels in normalised coordinates.

    Panel coordinates are t in [0,1] left-to-right and v in [0,1] bottom-to-top,
    which keeps the series-generating code readable and free of pixel maths.
    """

    def __init__(self, w=640, h=210, ml=52, mr=16, mt=18, mb=30, panels=1, gap=16):
        self.w, self.h = w, h
        self.ml, self.mr, self.mt, self.mb = ml, mr, mt, mb
        self.panels, self.gap = panels, gap
        self.ph = (h - mt - mb - gap * (panels - 1)) / panels
        self.parts: list[str] = []

    # --- coordinate mapping
    def X(self, t: float) -> float:
        return self.ml + t * (self.w - self.ml - self.mr)

    def Y(self, v: float, p: int = 0) -> float:
        top = self.mt + p * (self.ph + self.gap)
        return top + (1 - v) * self.ph

    # --- drawing
    def add(self, s: str) -> None:
        self.parts.append(s)

    def frame(self, p: int = 0) -> "Fig":
        self.add(f'<line class="ax" x1="{self.X(0):.1f}" y1="{self.Y(0,p):.1f}" '
                 f'x2="{self.X(1):.1f}" y2="{self.Y(0,p):.1f}"/>')
        self.add(f'<line class="ax" x1="{self.X(0):.1f}" y1="{self.Y(0,p):.1f}" '
                 f'x2="{self.X(0):.1f}" y2="{self.Y(1,p):.1f}"/>')
        return self

    def series(self, pts, p=0, cls="s1", dash=None, width=None):
        d = " ".join(f"{self.X(t):.1f},{self.Y(v, p):.1f}" for t, v in pts)
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        extra += f' stroke-width="{width}"' if width else ""
        self.add(f'<polyline class="{cls}" points="{d}"{extra}/>')
        return self

    def area(self, pts, p=0, cls="fill1", base=0.0):
        if not pts:
            return self
        d = f"M {self.X(pts[0][0]):.1f},{self.Y(base, p):.1f} "
        d += " ".join(f"L {self.X(t):.1f},{self.Y(v, p):.1f}" for t, v in pts)
        d += f" L {self.X(pts[-1][0]):.1f},{self.Y(base, p):.1f} Z"
        self.add(f'<path class="{cls}" d="{d}"/>')
        return self

    def hline(self, v, p=0, cls="ref", dash="4 4", label=None, at=1.0):
        self.add(f'<line class="{cls}" x1="{self.X(0):.1f}" y1="{self.Y(v,p):.1f}" '
                 f'x2="{self.X(1):.1f}" y2="{self.Y(v,p):.1f}" stroke-dasharray="{dash}"/>')
        if label:
            self.text(self.X(at) - 4, self.Y(v, p) - 5, label, cls="lbl", anchor="end")
        return self

    def vline(self, t, p=0, cls="ref", dash="3 3", label=None, top=1.0):
        self.add(f'<line class="{cls}" x1="{self.X(t):.1f}" y1="{self.Y(0,p):.1f}" '
                 f'x2="{self.X(t):.1f}" y2="{self.Y(top,p):.1f}" stroke-dasharray="{dash}"/>')
        if label:
            self.text(self.X(t), self.Y(top, p) - 5, label, cls="lbl", anchor="middle")
        return self

    def marker(self, t, v, p=0, cls="mk", r=3.5):
        self.add(f'<circle class="{cls}" cx="{self.X(t):.1f}" cy="{self.Y(v,p):.1f}" r="{r}"/>')
        return self

    def text(self, px, py, s, cls="lbl", anchor="start"):
        self.add(f'<text class="{cls}" x="{px:.1f}" y="{py:.1f}" text-anchor="{anchor}">'
                 f'{esc(s)}</text>')
        return self

    def ylabel(self, s, p=0, cls="axl"):
        px, py = self.ml - 9, self.Y(0.5, p)
        self.add(f'<text class="{cls}" x="{px:.1f}" y="{py:.1f}" text-anchor="middle" '
                 f'transform="rotate(-90 {px:.1f} {py:.1f})">{esc(s)}</text>')
        return self

    def xlabel(self, s, cls="axl"):
        self.add(f'<text class="{cls}" x="{self.X(0.5):.1f}" y="{self.h - 8:.1f}" '
                 f'text-anchor="middle">{esc(s)}</text>')
        return self

    def note(self, t, v, s, p=0, anchor="middle", cls="ann"):
        self.text(self.X(t), self.Y(v, p), s, cls=cls, anchor=anchor)
        return self

    def box(self, x, y, w, h, cls="bx", rx=7):
        self.add(f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" '
                 f'height="{h:.1f}" rx="{rx}"/>')
        return self

    def arrow(self, x1, y1, x2, y2, cls="arr"):
        self.add(f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" '
                 f'y2="{y2:.1f}" marker-end="url(#ah)"/>')
        return self

    def render(self) -> str:
        return (f'<svg class="fig" viewBox="0 0 {self.w} {self.h}" '
                f'role="img" preserveAspectRatio="xMidYMid meet">'
                f'{ARROW_DEF}{"".join(self.parts)}</svg>')


ARROW_DEF = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" '
             'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
             '<path d="M0,0 L10,5 L0,10 z" class="ahd"/></marker></defs>')


def esc(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def line(n=140):
    """n evenly spaced t values in [0,1]."""
    return [i / (n - 1) for i in range(n)]


# --------------------------------------------------------------------------- signal shapes


def f_sig_step():
    f = Fig().frame()
    ts = line()
    nz = smooth(noise(len(ts), 11, 0.09))
    pts = [(t, (0.30 if t < 0.45 else 0.68) + nz[i]) for i, t in enumerate(ts)]
    f.series(pts)
    f.vline(0.45, label="the step", top=0.95, cls="mkline")
    f.note(0.20, 0.14, "old level")
    f.note(0.75, 0.90, "new level, sustained")
    f.ylabel("value").xlabel("time")
    return f.render()


def f_sig_step_variance():
    """The strongest tell: an instrument step changes noise character too."""
    f = Fig(h=230, panels=2)
    ts = line()
    for p, (seed, lab, after_noise) in enumerate(
            [(21, "Environmental step — noise character preserved", 0.09),
             (22, "Instrument step — noise character also changed", 0.028)]):
        f.frame(p)
        nz_a = smooth(noise(len(ts), seed, 0.09))
        nz_b = smooth(noise(len(ts), seed + 7, after_noise))
        pts = [(t, (0.32 if t < 0.5 else 0.66) + (nz_a[i] if t < 0.5 else nz_b[i]))
               for i, t in enumerate(ts)]
        f.series(pts, p=p, cls="s1" if p == 0 else "s2")
        f.vline(0.5, p=p)
        f.text(f.X(0.0), f.Y(1.02, p), lab, cls="cap")
    f.xlabel("time")
    return f.render()


def f_sig_spike():
    f = Fig().frame()
    ts = line(180)
    nz = smooth(noise(len(ts), 5, 0.07))
    pts = []
    for i, t in enumerate(ts):
        v = 0.42 + nz[i]
        if abs(t - 0.36) < 0.008:
            v = 0.93
        if abs(t - 0.68) < 0.006:
            v = 0.86
        pts.append((t, v))
    f.series(pts)
    f.marker(0.36, 0.93, cls="mkw")
    f.marker(0.68, 0.86, cls="mkw")
    f.note(0.36, 1.04, "isolated, returns immediately")
    f.ylabel("value").xlabel("time")
    return f.render()


def f_sig_transient():
    """Water hammer: sharp excursion then rapidly damped oscillation."""
    f = Fig().frame()
    ts = line(400)
    pts = []
    for t in ts:
        if t < 0.30:
            v = 0.50
        else:
            u = (t - 0.30) * 22
            v = 0.50 + 0.42 * math.exp(-u * 0.42) * math.cos(u * 2.1)
        pts.append((t, max(0.02, min(0.99, v))))
    f.series(pts)
    f.hline(0.50, label="normal operating pressure")
    f.vline(0.30, cls="mkline")
    f.text(f.X(0.285), f.Y(0.88), "pump trip", cls="lbl", anchor="end")
    f.note(0.46, 0.99, "peak may exceed pipe rating", anchor="start")
    f.note(0.46, 0.06, "low-pressure phase — intrusion risk", anchor="start")
    f.ylabel("pressure").xlabel("time (seconds, not minutes)")
    return f.render()


def f_sig_drift():
    f = Fig().frame()
    ts = line()
    nz = smooth(noise(len(ts), 31, 0.055))
    f.series([(t, 0.28 + 0.42 * t ** 1.6 + nz[i]) for i, t in enumerate(ts)], cls="s2")
    nz2 = smooth(noise(len(ts), 32, 0.055))
    f.series([(t, 0.30 + nz2[i]) for i, t in enumerate(ts)], cls="s3", dash="5 4")
    f.note(0.80, 0.90, "drifting channel", anchor="end")
    f.note(0.80, 0.20, "stable reference channel (EC)", anchor="end")
    f.ylabel("value").xlabel("days to weeks")
    return f.render()


def f_sig_sawtooth():
    """The near-proof: drift that resets on the technician's calendar."""
    f = Fig().frame()
    ts = line(300)
    svc = [0.25, 0.5, 0.75]
    pts = []
    nz = smooth(noise(len(ts), 41, 0.035))
    for i, t in enumerate(ts):
        last = max([0.0] + [s for s in svc if s <= t])
        pts.append((t, 0.25 + 2.0 * (t - last) ** 1.35 + nz[i]))
    f.series(pts, cls="s2")
    for s in svc:
        f.vline(s, cls="mkline", dash="3 3")
        f.marker(s, 0.25, cls="mkg")
    f.text(f.X(svc[1]), f.Y(1.06), "service visits", cls="lbl", anchor="middle")
    f.note(0.16, 0.62, "fouling accumulates", anchor="start")
    f.ylabel("turbidity").xlabel("weeks to months")
    return f.render()


def f_sig_flatline():
    f = Fig(h=230, panels=2)
    ts = line(200)
    # panel 0: healthy diel pair
    f.frame(0)
    do = [(t, 0.5 + 0.33 * math.sin(2 * math.pi * (t * 3 - 0.25))) for t in ts]
    ph = [(t, 0.5 + 0.30 * math.sin(2 * math.pi * (t * 3 - 0.25))) for t in ts]
    f.series(do, p=0, cls="s1")
    f.series(ph, p=0, cls="s3", dash="5 4")
    f.text(f.X(0.0), f.Y(1.06, 0), "Healthy: DO and pH both cycle, in phase", cls="cap")
    # panel 1: pH has lost amplitude
    f.frame(1)
    nz = smooth(noise(len(ts), 61, 0.02))
    f.series(do, p=1, cls="s1")
    f.series([(t, 0.5 + nz[i]) for i, t in enumerate(ts)], p=1, cls="s2", dash="5 4")
    f.text(f.X(0.0), f.Y(1.06, 1), "Failed: DO still cycles, pH has flattened — "
                                   "the electrode is dead in service", cls="cap")
    f.xlabel("time (three days)")
    return f.render()


def f_sig_diel():
    f = Fig().frame()
    ts = line(240)
    do = [(t, 0.48 + 0.34 * math.sin(2 * math.pi * (t - 0.30))) for t in ts]
    f.area(do, cls="fill1", base=0.0)
    f.series(do)
    ph = [(t, 0.46 + 0.26 * math.sin(2 * math.pi * (t - 0.30))) for t in ts]
    f.series(ph, cls="s3", dash="5 4")
    f.vline(0.05, dash="2 4")
    f.vline(0.55, dash="2 4")
    f.note(0.05, 1.03, "dawn min")
    f.note(0.55, 1.03, "afternoon max")
    f.note(0.80, 0.86, "DO", anchor="start")
    f.note(0.80, 0.60, "pH", anchor="start")
    f.ylabel("value").xlabel("24 hours")
    return f.render()


def f_sig_hysteresis():
    """Clockwise turbidity-discharge loop."""
    f = Fig(w=460, h=270, ml=54, mb=42).frame()
    up, dn = [], []
    for i in range(60):
        u = i / 59
        q = 0.10 + 0.80 * u
        up.append((q, 0.12 + 0.78 * u ** 0.62))
    for i in range(60):
        u = i / 59
        q = 0.90 - 0.80 * u
        dn.append((q, 0.90 - 0.78 * u ** 0.45))
    f.series(up, cls="s1", width=2.4)
    f.series(dn, cls="s2", width=2.4, dash="6 4")
    f.marker(0.50, 0.12 + 0.78 * 0.5 ** 0.62, cls="mkw")
    f.marker(0.50, 0.90 - 0.78 * 0.5 ** 0.45, cls="mkw")
    f.note(0.30, 0.72, "rising limb", anchor="start")
    f.note(0.66, 0.30, "falling limb", anchor="start")
    f.ylabel("turbidity").xlabel("discharge")
    return f.render()


def f_sig_clipping():
    f = Fig().frame()
    ts = line(240)
    pts = []
    for t in ts:
        v = 0.18 + 0.95 * math.exp(-((t - 0.46) ** 2) / 0.012)
        pts.append((t, min(v, 0.82)))
    f.series(pts)
    true = [(t, 0.18 + 0.95 * math.exp(-((t - 0.46) ** 2) / 0.012)) for t in ts]
    f.series([(t, min(v, 1.0)) for t, v in true], cls="s4", dash="3 4")
    f.hline(0.82, label="sensor range limit", cls="warn", dash="6 4")
    f.note(0.46, 0.93, "true peak, never recorded")
    f.ylabel("turbidity").xlabel("time")
    return f.render()


def f_sig_ramp():
    f = Fig().frame()
    ts = line(240)
    pts = []
    for t in ts:
        if t < 0.20:
            v = 0.16
        elif t < 0.30:
            v = 0.16 + 0.70 * ((t - 0.20) / 0.10) ** 1.3
        else:
            v = 0.16 + 0.70 * math.exp(-(t - 0.30) * 4.6)
        pts.append((t, v))
    f.area(pts, cls="fill1")
    f.series(pts)
    f.text(f.X(0.255), f.Y(1.02), "fast rise (input)", cls="lbl", anchor="middle")
    f.text(f.X(0.62), f.Y(0.60), "slow recession (storage draining)", cls="lbl", anchor="start")
    f.ylabel("value").xlabel("time")
    return f.render()


def f_sig_dropout():
    f = Fig().frame()
    ts = line(240)
    nz = smooth(noise(len(ts), 77, 0.07))
    seg_a = [(t, 0.30 + nz[i]) for i, t in enumerate(ts) if t < 0.34]
    seg_b = [(t, 0.30 + nz[i]) for i, t in enumerate(ts) if t > 0.62]
    true = [(t, 0.30 + 0.60 * math.exp(-((t - 0.48) ** 2) / 0.006) + nz[i])
            for i, t in enumerate(ts) if 0.34 <= t <= 0.62]
    f.add(f'<rect class="gap" x="{f.X(0.34):.1f}" y="{f.Y(1.0):.1f}" '
          f'width="{f.X(0.62) - f.X(0.34):.1f}" height="{f.Y(0) - f.Y(1.0):.1f}"/>')
    f.series(seg_a)
    f.series(seg_b)
    f.series(true, cls="s4", dash="3 4")
    f.series([(0.34, 0.30 + nz[0]), (0.62, 0.30 + nz[0])], cls="warn", dash="6 4")
    f.note(0.48, 0.98, "storm peak, not recorded")
    f.note(0.48, 0.15, "linear interpolation")
    f.ylabel("turbidity").xlabel("time")
    return f.render()


def f_sig_noise():
    f = Fig().frame()
    ts = line(300)
    a = smooth(noise(len(ts), 91, 0.06))
    b = noise(len(ts), 92, 0.34)
    pts = [(t, 0.48 + (a[i] if t < 0.45 else b[i])) for i, t in enumerate(ts)]
    f.series(pts)
    f.vline(0.45, cls="mkline")
    f.note(0.22, 0.90, "normal scatter")
    f.note(0.72, 0.95, "variance change, mean unchanged")
    f.ylabel("value").xlabel("time")
    return f.render()


# --------------------------------------------------------------------------- concepts


def f_three_layer():
    f = Fig(w=640, h=210, ml=10, mr=10, mt=10, mb=10)
    labels = [
        ("1. Physical state", "What the water is actually doing.\nDO really is 3.1 mg/L.", "bx1"),
        ("2. Sensor response", "Filtered through drift, fouling, lag.\nThe optode reads 3.6 mg/L.", "bx2"),
        ("3. Data record", "Filtered through gaps, unit changes,\nQA flags, backfilled corrections.", "bx3"),
    ]
    bw, gap = 186, 26
    for i, (title, body, cls) in enumerate(labels):
        x = 12 + i * (bw + gap)
        f.box(x, 34, bw, 118, cls=cls)
        f.text(x + bw / 2, 60, title, cls="bxt", anchor="middle")
        for j, ln in enumerate(body.split("\n")):
            f.text(x + bw / 2, 84 + j * 16, ln, cls="bxb", anchor="middle")
        if i < 2:
            f.arrow(x + bw + 5, 93, x + bw + gap - 5, 93)
    f.text(320, 22, "Confusing these three layers is the most common modelling error",
           cls="cap", anchor="middle")
    f.text(320, 176, "A model trained on layer 3 while you reason about layer 1",
           cls="ann", anchor="middle")
    f.text(320, 192, "will learn the maintenance schedule.", cls="ann", anchor="middle")
    return f.render()


def f_decomposition():
    """The five components every water series decomposes into."""
    rows = [
        ("Seasonal", "months–years", lambda t: 0.5 + 0.36 * math.sin(2 * math.pi * (t - 0.25)), "s3"),
        ("Diel", "hours", lambda t: 0.5 + 0.34 * math.sin(2 * math.pi * t * 6), "s1"),
        ("Event", "minutes–days", lambda t: 0.16 + 0.74 * math.exp(-((t - 0.42) ** 2) / 0.004)
         + 0.55 * math.exp(-((t - 0.72) ** 2) / 0.0015), "s2"),
        ("Instrument", "days–weeks", lambda t: 0.22 + 2.4 * ((t % 0.34) ** 1.4), "s5"),
        ("Noise", "seconds", None, "s4"),
    ]
    f = Fig(w=640, h=330, ml=112, mr=14, mt=16, mb=26, panels=5, gap=8)
    ts = line(220)
    nz = smooth(noise(len(ts), 101, 0.10))
    for p, (name, scale, fn, cls) in enumerate(rows):
        f.frame(p)
        if fn:
            pts = [(t, max(0.03, min(0.97, fn(t)))) for t in ts]
        else:
            pts = [(t, 0.5 + nz[i] * 3.2) for i, t in enumerate(ts)]
            pts = [(t, max(0.03, min(0.97, v))) for t, v in pts]
        f.series(pts, p=p, cls=cls, width=1.6)
        f.text(f.ml - 10, f.Y(0.62, p), name, cls="rowl", anchor="end")
        f.text(f.ml - 10, f.Y(0.18, p), scale, cls="rows", anchor="end")
    f.xlabel("Naming which component you are predicting is the first modelling decision")
    return f.render()


def f_do_pond():
    """Pond DO over 24 h with the dawn danger window and the 3 mg/L target."""
    f = Fig(w=640, h=250, mb=42).frame()
    ts = line(300)
    PEAK_T = 0.56  # mid-to-late afternoon, lagging solar noon

    def curve(peak, dawn_min):
        """Photosynthesis outpaces respiration by day; respiration alone all night."""
        pts = []
        for t in ts:
            if t <= PEAK_T:
                u = math.sin(math.pi / 2 * t / PEAK_T) ** 1.25
                v = dawn_min + (peak - dawn_min) * u
            else:
                u = (t - PEAK_T) / (1 - PEAK_T)
                v = peak - (peak - dawn_min) * u ** 1.08
            pts.append((t, max(0.04, min(0.97, v))))
        return pts

    dense = curve(0.90, 0.14)
    light = curve(0.60, 0.40)
    f.add(f'<rect class="danger" x="{f.X(0.84):.1f}" y="{f.Y(1.0):.1f}" '
          f'width="{f.X(1.0) - f.X(0.84):.1f}" height="{f.Y(0) - f.Y(1.0):.1f}"/>')
    f.area(dense, cls="fill1")
    f.series(dense, cls="s1", width=2.4)
    f.series(light, cls="s3", dash="5 4")
    f.hline(0.24, cls="warn", dash="6 4", label="~3 mg/L practical minimum", at=0.52)
    f.note(0.92, 1.02, "pre-dawn")
    f.note(0.56, 0.99, "dense bloom")
    f.note(0.40, 0.60, "light bloom", anchor="end")
    f.marker(1.0, dense[-1][1], cls="mkw", r=4.5)
    f.ylabel("dissolved oxygen").xlabel("dawn → noon → dusk → dawn")
    return f.render()


def f_orp_breakpoints():
    f = Fig(w=640, h=240, mb=40).frame()
    ts = line(300)
    pts = []
    for t in ts:
        if t < 0.30:                       # aerobic, nitrifying
            v = 0.84 - 0.10 * t
        elif t < 0.42:                     # ammonia valley: nitrification completes
            v = 0.81 + 0.16 * (t - 0.30) / 0.12
        elif t < 0.62:                     # anoxic, denitrifying
            v = 0.97 - 0.52 * (t - 0.42) / 0.20
        elif t < 0.72:                     # nitrate knee
            v = 0.45 - 0.30 * (t - 0.62) / 0.10
        else:                              # anaerobic / sulphide
            v = 0.15 - 0.10 * (t - 0.72)
        pts.append((t, max(0.03, v)))
    nz = smooth(noise(len(ts), 131, 0.035))
    f.series([(t, v + nz[i]) for i, (t, v) in enumerate(pts)], cls="s2")
    f.marker(0.36, 0.90, cls="mkw", r=4.5)
    f.marker(0.655, 0.34, cls="mkw", r=4.5)
    f.note(0.36, 1.02, "ammonia valley — stop aerating")
    f.note(0.72, 0.56, "nitrate knee — stop mixing", anchor="start")
    for v, name in ((0.72, "aerobic"), (0.44, "anoxic"), (0.14, "anaerobic")):
        f.add(f'<line class="ref" x1="{f.X(0):.1f}" y1="{f.Y(v):.1f}" '
              f'x2="{f.X(0.24):.1f}" y2="{f.Y(v):.1f}" stroke-dasharray="2 5"/>')
        f.text(f.X(0.25), f.Y(v) + 3.5, name, cls="lbl", anchor="start")
    f.ylabel("ORP (mV)").xlabel("one treatment cycle")
    return f.render()


def f_nitrification():
    f = Fig(w=640, h=240, mb=40).frame()
    ts = line(260)
    nh4, no2, no3 = [], [], []
    for t in ts:
        nh4.append((t, 0.12 + 0.72 * math.exp(-((t - 0.30) ** 2) / 0.010)))
        no2.append((t, 0.10 + 0.55 * math.exp(-((t - 0.52) ** 2) / 0.014)))
        no3.append((t, 0.10 + 0.62 / (1 + math.exp(-(t - 0.60) * 14))))
    f.series(nh4, cls="s2", width=2.4)
    f.series(no2, cls="s5", width=2.4)
    f.series(no3, cls="s3", width=2.4, dash="5 4")
    f.vline(0.30, dash="2 4")
    f.vline(0.52, dash="2 4")
    f.note(0.30, 1.02, "① ammonia rises")
    f.note(0.56, 0.82, "② nitrite follows, lagged", anchor="start")
    f.note(0.86, 0.60, "nitrate", anchor="end")
    f.add(f'<line class="arr" x1="{f.X(0.32):.1f}" y1="{f.Y(0.90):.1f}" '
          f'x2="{f.X(0.50):.1f}" y2="{f.Y(0.90):.1f}" marker-end="url(#ah)"/>')
    f.text(f.X(0.41), f.Y(0.95), "hours to days", cls="lbl", anchor="middle")
    f.ylabel("concentration").xlabel("time after a feed increase or a shock")
    return f.render()


def f_saturation():
    f = Fig(w=640, h=250, panels=2, gap=18, mb=40)
    ts = line(240)
    # panel 0 -- temperature drives DO in mg/L down
    f.frame(0)
    temp = [(t, 0.30 + 0.42 * max(0.0, math.sin(math.pi * (t - 0.15) / 0.7))) for t in ts]
    do_mgl = [(t, 0.72 - 0.34 * max(0.0, math.sin(math.pi * (t - 0.15) / 0.7))) for t in ts]
    f.series(temp, p=0, cls="s2", dash="5 4")
    f.series(do_mgl, p=0, cls="s1")
    f.text(f.X(0.0), f.Y(1.10, 0), "Raw channels: DO in mg/L falls all afternoon", cls="cap")
    f.note(0.86, 0.80, "temperature", p=0, anchor="end")
    f.note(0.86, 0.16, "DO mg/L", p=0, anchor="end")
    # panel 1 -- percent saturation is flat: nothing biological happened
    f.frame(1)
    nz = smooth(noise(len(ts), 151, 0.05))
    f.series([(t, 0.55 + nz[i]) for i, t in enumerate(ts)], p=1, cls="s3")
    f.hline(0.55, p=1, dash="3 4", label="100% saturation")
    f.text(f.X(0.0), f.Y(1.10, 1), "After the transform: percent saturation is flat — "
                                   "it was pure solubility physics", cls="cap")
    f.xlabel("Divide out what you already know, then model the residual")
    return f.render()


# --------------------------------------------------------------------------- event fingerprints


def _panel_series(f, p, fn, cls, label, dash=None):
    ts = line(220)
    pts = [(t, max(0.04, min(0.96, fn(t)))) for t in ts]
    f.frame(p)
    f.series(pts, p=p, cls=cls, dash=dash, width=2)
    f.text(f.ml - 10, f.Y(0.5, p), label, cls="rowl", anchor="end")
    return pts


def f_storm_fingerprint():
    f = Fig(w=640, h=340, ml=126, mr=16, mt=22, mb=34, panels=4, gap=10)
    _panel_series(f, 0, lambda t: 0.14 + 0.74 * math.exp(-((t - 0.46) ** 2) / 0.010), "s3",
                  "Discharge")
    _panel_series(f, 1, lambda t: 0.12 + 0.78 * math.exp(-((t - 0.38) ** 2) / 0.007), "s2",
                  "Turbidity ↑")
    _panel_series(f, 2, lambda t: 0.80 - 0.62 * math.exp(-((t - 0.44) ** 2) / 0.011), "s1",
                  "Conductivity ↓")
    _panel_series(f, 3, lambda t: 0.14 + 0.60 * math.exp(-((t - 0.34) ** 2) / 0.009), "s5",
                  "fDOM ↑")
    f.vline(0.46, p=0, dash="2 4")
    f.vline(0.38, p=1, dash="2 4")
    f.text(f.X(0.40), f.Y(0.80, 1), "peaks BEFORE discharge", cls="ann", anchor="start")
    f.text(320, 15, "Storm runoff: the conductivity-down / turbidity-up pair is the signature",
           cls="cap", anchor="middle")
    f.xlabel("time")
    return f.render()


def f_turnover_fingerprint():
    f = Fig(w=640, h=250, ml=118, mr=16, mt=22, mb=34, panels=3, gap=10)
    step = lambda base, delta, sharp=0.052: (
        lambda t: base + delta / (1 + math.exp(-(t - 0.44) / sharp)))
    _panel_series(f, 0, step(0.68, -0.52), "s3", "Surface DO ↓")
    _panel_series(f, 1, step(0.20, 0.58), "s2", "Turbidity ↑")
    _panel_series(f, 2, step(0.24, 0.50), "s1", "Conductivity ↑")
    for p in range(3):
        f.vline(0.44, p=p, dash="2 4")
    f.text(320, 15, "Turnover: the temperature profile collapses and everything moves at once",
           cls="cap", anchor="middle")
    f.xlabel("Hours. Without a multi-depth temperature profile you cannot confirm this.")
    return f.render()


def f_bloom_crash():
    f = Fig(w=640, h=250, mb=44).frame()
    ts = line(400)
    pts = []
    for t in ts:
        amp = 0.34 if t < 0.44 else max(0.03, 0.34 * math.exp(-(t - 0.44) * 9))
        mid = 0.56 if t < 0.44 else 0.56 - 0.40 * (1 - math.exp(-(t - 0.44) * 3.4))
        pts.append((t, max(0.03, min(0.98, mid + amp * math.sin(2 * math.pi * (t * 7 - 0.25))))))
    f.series(pts, cls="s1")
    f.hline(0.13, cls="warn", dash="6 4", label="critical threshold", at=0.36)
    f.vline(0.44, cls="mkline", top=0.98)
    f.note(0.22, 0.99, "healthy: large swing")
    f.note(0.72, 0.68, "amplitude collapses", anchor="middle")
    f.ylabel("dissolved oxygen").xlabel("days")
    return f.render()


def f_pressure_grid():
    """Four pressure/flow sign combinations and what each one means."""
    f = Fig(w=640, h=286, ml=8, mr=8, mt=34, mb=8)
    cells = [
        ("Pressure ↓   Flow ↑", "Burst or main break", "large offtake opened", "bx4"),
        ("Pressure ↓   Flow →", "Sensor zero shift", "or an upstream partial closure", "bx2"),
        ("Pressure ↑   Flow ↓", "Downstream valve closed", "zone isolated", "bx3"),
        ("Pressure ↑   Flow ↑", "Pump started", "or a PRV setpoint change", "bx1"),
    ]
    bw, bh, gx, gy = 302, 108, 16, 16
    for i, (sig, meaning, sub, cls) in enumerate(cells):
        x = 8 + (i % 2) * (bw + gx)
        y = 40 + (i // 2) * (bh + gy)
        f.box(x, y, bw, bh, cls=cls)
        f.text(x + 18, y + 30, sig, cls="bxt")
        f.text(x + 18, y + 58, meaning, cls="bxm")
        f.text(x + 18, y + 80, sub, cls="bxb")
    f.text(320, 20, "Reading a sudden pressure jump: the flow channel is the discriminator",
           cls="cap", anchor="middle")
    return f.render()


def f_biofilter():
    f = Fig(w=640, h=250, ml=118, mr=16, mt=22, mb=34, panels=3, gap=10)
    _panel_series(f, 0, lambda t: 0.14 + 0.70 * math.exp(-((t - 0.32) ** 2) / 0.012), "s2",
                  "Ammonia ①")
    _panel_series(f, 1, lambda t: 0.12 + 0.62 * math.exp(-((t - 0.56) ** 2) / 0.016), "s5",
                  "Nitrite ②")
    _panel_series(f, 2, lambda t: 0.16 + 0.56 / (1 + math.exp(-(t - 0.66) * 12)), "s3",
                  "Nitrate")
    f.vline(0.32, p=0, dash="2 4")
    f.vline(0.56, p=1, dash="2 4")
    f.text(320, 15, "Biofilter breakthrough: ammonia first, nitrite second",
           cls="cap", anchor="middle")
    f.xlabel("Feed increase at t=0. A simultaneous rise means something else — "
             "check dilution and the sensors.")
    return f.render()


# --------------------------------------------------------------------------- chapter openers

_OPENER_MOTIFS = {
    "start":      ("wave", 3),
    "contexts":   ("layers", 3),
    "parameters": ("bars", 9),
    "sensors":    ("probe", 4),
    "signatures": ("shapes", 5),
    "causes":     ("burst", 4),
    "pitfalls":   ("trap", 5),
    "methods":    ("fit", 3),
    "datasets":   ("grid", 6),
    "standards":  ("rule", 4),
}


def opener(chapter_id: str, color: str) -> str:
    """A small procedural strip graphic for a chapter header."""
    motif, n = _OPENER_MOTIFS.get(chapter_id, ("wave", 3))
    W, H = 640, 68
    p = [f'<svg class="opener" viewBox="0 0 {W} {H}" preserveAspectRatio="none" role="img">']
    st = f'stroke="{color}" fill="none" stroke-width="1.6" stroke-linecap="round"'
    stf = f'fill="{color}"'

    if motif == "wave":
        for k in range(n):
            pts = " ".join(f"{x},{34 + (10 + k * 7) * math.sin(x / 46 + k * 1.1):.1f}"
                           for x in range(0, W + 1, 8))
            p.append(f'<polyline points="{pts}" {st} opacity="{0.5 - k * 0.13:.2f}"/>')
    elif motif == "layers":
        for k in range(n):
            y = 16 + k * 17
            pts = " ".join(f"{x},{y + 4 * math.sin(x / 70 + k):.1f}" for x in range(0, W + 1, 10))
            p.append(f'<polyline points="{pts}" {st} opacity="{0.55 - k * 0.14:.2f}"/>')
    elif motif == "bars":
        for k in range(n):
            x = 24 + k * ((W - 48) / (n - 1))
            h = 12 + 34 * abs(math.sin(k * 1.3))
            p.append(f'<rect x="{x:.1f}" y="{54 - h:.1f}" width="7" height="{h:.1f}" '
                     f'rx="3" {stf} opacity="{0.24 + 0.05 * (k % 4):.2f}"/>')
    elif motif == "probe":
        for k in range(n):
            x = 70 + k * ((W - 140) / (n - 1))
            p.append(f'<line x1="{x:.1f}" y1="12" x2="{x:.1f}" y2="46" {st} opacity="0.45"/>')
            p.append(f'<circle cx="{x:.1f}" cy="50" r="5" {stf} opacity="0.34"/>')
        pts = " ".join(f"{x},{58 + 3 * math.sin(x / 30):.1f}" for x in range(0, W + 1, 10))
        p.append(f'<polyline points="{pts}" {st} opacity="0.28"/>')
    elif motif == "shapes":
        seg = W / n
        for k in range(n):
            x0 = k * seg + 10
            w = seg - 20
            if k == 0:      # step
                pts = f"{x0},46 {x0+w*.45:.0f},46 {x0+w*.45:.0f},20 {x0+w:.0f},20"
            elif k == 1:    # spike
                pts = (f"{x0},40 {x0+w*.4:.0f},40 {x0+w*.5:.0f},12 "
                       f"{x0+w*.6:.0f},40 {x0+w:.0f},40")
            elif k == 2:    # drift
                pts = " ".join(f"{x0+w*i/20:.0f},{46 - 26*(i/20)**1.6:.0f}" for i in range(21))
            elif k == 3:    # sawtooth
                pts = (f"{x0},44 {x0+w*.3:.0f},20 {x0+w*.3:.0f},44 "
                       f"{x0+w*.65:.0f},20 {x0+w*.65:.0f},44 {x0+w:.0f},24")
            else:           # diel
                pts = " ".join(f"{x0+w*i/24:.0f},{32 - 15*math.sin(2*math.pi*i/12):.0f}"
                               for i in range(25))
            p.append(f'<polyline points="{pts}" {st} opacity="0.5"/>')
    elif motif == "burst":
        for k in range(n):
            cx = 80 + k * ((W - 160) / (n - 1))
            for r in (7, 15, 24):
                p.append(f'<circle cx="{cx:.1f}" cy="34" r="{r}" {st} '
                         f'opacity="{0.42 - r * 0.011:.2f}"/>')
    elif motif == "trap":
        for k in range(n):
            x = 50 + k * ((W - 100) / (n - 1))
            p.append(f'<path d="M{x:.1f},14 L{x+13:.1f},50 L{x-13:.1f},50 Z" {st} '
                     f'opacity="0.42"/>')
            p.append(f'<circle cx="{x:.1f}" cy="41" r="2.4" {stf} opacity="0.5"/>')
    elif motif == "fit":
        pts = []
        for i in range(0, 61):
            x = i * (W / 60)
            pts.append(f"{x:.0f},{40 - 20 * math.sin(i / 9):.0f}")
        p.append(f'<polyline points="{" ".join(pts)}" {st} opacity="0.42"/>')
        for i in range(0, 61, 4):
            x = i * (W / 60)
            y = 40 - 20 * math.sin(i / 9) + (6 * math.sin(i * 2.7) if i % 8 else -5)
            p.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.6" {stf} opacity="0.34"/>')
    elif motif == "grid":
        for k in range(n):
            for j in range(4):
                x = 40 + k * ((W - 80) / (n - 1))
                y = 14 + j * 13
                p.append(f'<rect x="{x:.0f}" y="{y}" width="16" height="7" rx="2" {stf} '
                         f'opacity="{0.14 + 0.06 * ((k + j) % 4):.2f}"/>')
    else:  # rule
        for k in range(n):
            y = 16 + k * 12
            p.append(f'<line x1="40" y1="{y}" x2="{W - 40 - k * 46}" y2="{y}" {st} '
                     f'opacity="{0.44 - k * 0.08:.2f}"/>')
    p.append("</svg>")
    return "".join(p)


# --------------------------------------------------------------------------- registry

FIGURES = {
    # signal shapes
    "sig-step": f_sig_step,
    "sig-step-variance": f_sig_step_variance,
    "sig-spike": f_sig_spike,
    "sig-transient": f_sig_transient,
    "sig-drift": f_sig_drift,
    "sig-sawtooth": f_sig_sawtooth,
    "sig-flatline": f_sig_flatline,
    "sig-diel": f_sig_diel,
    "sig-hysteresis": f_sig_hysteresis,
    "sig-clipping": f_sig_clipping,
    "sig-ramp": f_sig_ramp,
    "sig-dropout": f_sig_dropout,
    "sig-noise": f_sig_noise,
    # concepts
    "three-layer": f_three_layer,
    "decomposition": f_decomposition,
    "do-pond": f_do_pond,
    "orp-breakpoints": f_orp_breakpoints,
    "nitrification": f_nitrification,
    "saturation": f_saturation,
    # event fingerprints
    "storm-fingerprint": f_storm_fingerprint,
    "turnover-fingerprint": f_turnover_fingerprint,
    "bloom-crash": f_bloom_crash,
    "pressure-grid": f_pressure_grid,
    "biofilter": f_biofilter,
}


def render(name: str) -> str:
    if name not in FIGURES:
        raise KeyError(name)
    return FIGURES[name]()


if __name__ == "__main__":
    for k in FIGURES:
        svg = render(k)
        print(f"{k:24s} {len(svg):6d} bytes")
