"""Ink, tone, lettering and time: everything a manga page needs, as self-contained SVG (CSS only)."""
import math
import random
import re
from functools import lru_cache
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

INK, PAPER, SPOT, MID = '#111', '#fff', '#ffd21f', '#c9c9c9'
FONTS = 'C:/Windows/Fonts/'
FACES = {'say': 'comicbd.ttf', 'hit': 'impact.ttf', 'big': 'ariblk.ttf', 'ar': 'DUBAI-BOLD.TTF', 'ui': 'segoeuib.ttf'}
SQUEEZE = {'say': .9}


def n(v):
    s = f'{v:.1f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


# ---------- lettering: always outlines, because GitHub blocks fonts inside images ----------
@lru_cache(None)
def face(key):
    f = TTFont(FONTS + FACES[key])
    return f, f.getBestCmap(), f.getGlyphSet(), f['head'].unitsPerEm


def width(s, size, font='say', track=0):
    f, cmap, gs, em = face(font)
    return sum(gs[cmap[ord(c)]].width for c in s) * size / em * SQUEEZE.get(font, 1) + track * (len(s) - 1)


def letters(s, x, y, size, font='say', anchor='middle', slant=0, track=0):
    """Path data for one line of text."""
    f, cmap, gs, em = face(font)
    k, sq = size / em, SQUEEZE.get(font, 1)
    w = width(s, size, font, track)
    x -= {'start': 0, 'middle': w / 2, 'end': w}[anchor]
    pen = SVGPathPen(gs, ntos=n)
    for c in s:
        g = gs[cmap[ord(c)]]
        g.draw(TransformPen(pen, (k * sq, 0, k * slant, -k, x, y)))
        x += g.width * k * sq + track
    return pen.getCommands()


def text(s, x, y, size, font='say', anchor='middle', fill=INK, slant=0, track=0, edge=0, edgec=PAPER, lead=1.12):
    d = ''.join(letters(l, x, y + i * size * lead, size, font, anchor, slant, track) for i, l in enumerate(s.split('\n')))
    if edge:
        return (f'<path d="{d}" fill="{edgec}" stroke="{edgec}" stroke-width="{edge}" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="{fill}"/>')
    return f'<path d="{d}" fill="{fill}"/>'


JOIN = {  # Arabic letter: isolated, final, initial, medial
    'ا': '\uFE8D\uFE8E\uFE8D\uFE8E', 'ب': '\uFE8F\uFE90\uFE91\uFE92', 'ت': '\uFE95\uFE96\uFE97\uFE98',
    'ش': '\uFEB5\uFEB6\uFEB7\uFEB8', 'ر': '\uFEAD\uFEAE\uFEAD\uFEAE', 'ي': '\uFEF1\uFEF2\uFEF3\uFEF4',
    'ع': '\uFEC9\uFECA\uFECB\uFECC', 'م': '\uFEE1\uFEE2\uFEE3\uFEE4', 'و': '\uFEED\uFEEE\uFEED\uFEEE'}


def arabic(word):
    """Shape a word by hand and return it in left-to-right drawing order."""
    out, joined = [], False
    for i, c in enumerate(word):
        nxt = i + 1 < len(word) and c not in 'اروdذز'
        out.append(JOIN[c][(3 if nxt else 1) if joined else (2 if nxt else 0)])
        joined = nxt
    return ''.join(reversed(out))


# ---------- the pen ----------
def curve(pts, per=7, closed=False):
    if len(pts) == 2:
        (a, b), (c, d) = pts
        return [(a + (c - a) * i / per, b + (d - b) * i / per) for i in range(per + 1)]
    p = [pts[-1]] + pts + pts[:2] if closed else [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for j in range(per):
            t = j / per
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t
                                   + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    out.append(p[-2])
    return out


def poly(pts):
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + 'z'


def stroke(pts, w=4, taper='both', per=7):
    """A pen line that swells and thins with pressure."""
    c = curve(pts, per)
    m = len(c) - 1
    prof = {'both': lambda t: math.sin(math.pi * t) ** .55 if 0 < t < 1 else 0, 'out': lambda t: (1 - t) ** .7,
            'in': lambda t: t ** .7, 'flat': lambda t: 1}[taper]
    a, b = [], []
    for i, (x, y) in enumerate(c):
        x0, y0 = c[max(i - 1, 0)]
        x1, y1 = c[min(i + 1, m)]
        l = math.hypot(x1 - x0, y1 - y0) or 1
        r = max(prof(i / m), .06) * w / 2
        nx, ny = -(y1 - y0) / l * r, (x1 - x0) / l * r
        a.append((x + nx, y + ny))
        b.append((x - nx, y - ny))
    return poly(a + b[::-1])


def solid(limbs, fill=INK, edge=0, edgec=PAPER):
    """Arms, legs, tails: each limb is (points, radius at the start, radius at the end). One shared outline."""
    out = ''
    for grow in ((edge, 0) if edge else (0,)):
        for pts, r0, r1 in limbs:
            c = curve(pts, 6)
            m, a, b = len(c) - 1, [], []
            for i, (x, y) in enumerate(c):
                (x0, y0), (x1, y1) = c[max(i - 1, 0)], c[min(i + 1, m)]
                l = math.hypot(x1 - x0, y1 - y0) or 1
                r = r0 + (r1 - r0) * i / m + grow
                a.append((x - (y1 - y0) / l * r, y + (x1 - x0) / l * r))
                b.append((x + (y1 - y0) / l * r, y - (x1 - x0) / l * r))
            out += f'<path d="{poly(a + b[::-1])}" fill="{edgec if grow else fill}"/>' + circ(*c[0], r0 + grow, edgec if grow else fill) + circ(*c[-1], r1 + grow, edgec if grow else fill)
    return out


def ink(*lines, fill=INK):
    """Each line is (points, width, taper)."""
    return f'<path fill="{fill}" d="{"".join(stroke(*l) for l in lines)}"/>'


def spikes(pts, bend=.16):
    """Closed shape through points, every edge bowed: hair, fur, flames."""
    d = f'M{n(pts[0][0])} {n(pts[0][1])}'
    for i, (x0, y0) in enumerate(pts):
        x1, y1 = pts[(i + 1) % len(pts)]
        s = bend if i % 2 == 0 else -bend
        d += f'Q{n((x0 + x1) / 2 + (y1 - y0) * s)} {n((y0 + y1) / 2 - (x1 - x0) * s)} {n(x1)} {n(y1)}'
    return d + 'z'


def shape(d, fill=PAPER, w=0, stroke=INK, extra=''):
    s = f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if w else ''
    return f'<path d="{d}" fill="{fill}"{s}{extra}/>'


def rect(x, y, w, h, fill=PAPER, line=0, r=0, stroke=INK):
    s = f' stroke="{stroke}" stroke-width="{line}"' if line else ''
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}"{s}{f" rx=%s" % chr(34) + n(r) + chr(34) if r else ""}/>'


def circ(x, y, r, fill=PAPER, line=0, ry=None, stroke=INK):
    s = f' stroke="{stroke}" stroke-width="{line}"' if line else ''
    return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(r)}" ry="{n(ry or r)}" fill="{fill}"{s}/>'


def g(inner, cls='', at=None, extra=''):
    t = f' transform="{at}"' if at else ''
    c = f' class="{cls}"' if cls else ''
    return f'<g{c}{t}{extra}>{inner}</g>'


# ---------- energy ----------
def focus(cx, cy, r0, r1, count=90, seed=1, thick=.022, squash=1, fill=INK, jitter=.35):
    """Concentration lines rushing towards a point."""
    rnd, d = random.Random(seed), ''
    for i in range(count):
        a = (i + rnd.uniform(-.4, .4)) / count * math.tau
        r = r0 * (1 + rnd.random() * jitter)
        h = thick * rnd.uniform(.25, 1)
        d += poly([(cx + math.cos(a) * r, cy + math.sin(a) * r * squash),
                   (cx + math.cos(a - h) * r1, cy + math.sin(a - h) * r1),
                   (cx + math.cos(a + h) * r1, cy + math.sin(a + h) * r1)])
    return shape(d, fill)


def rush(x, y, w, h, count=30, seed=1, ang=0, fill=INK, thick=5):
    """Parallel speed lines."""
    rnd, d = random.Random(seed), ''
    for _ in range(count):
        yy, l = y + rnd.random() * h, w * rnd.uniform(.3, 1)
        xx, t = x + rnd.random() * (w - l), thick * rnd.uniform(.2, 1)
        d += poly([(xx, yy), (xx + l * .5, yy - t / 2), (xx + l, yy), (xx + l * .5, yy + t / 2)])
    return g(shape(d, fill), at=f'rotate({ang} {n(x + w / 2)} {n(y + h / 2)})' if ang else None)


def burst(cx, cy, rx, ry, points=18, depth=.24, seed=3):
    rnd, p = random.Random(seed), []
    for i in range(points * 2):
        a = (i + rnd.uniform(-.25, .25)) / (points * 2) * math.tau
        k = 1 + rnd.uniform(-.02, .16) if i % 2 == 0 else 1 - depth + rnd.uniform(-.04, .04)
        p.append((cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k))
    return poly(p)


def bubble(cx, cy, rx, ry, tail=None, w=3.5, fill=PAPER):
    """A speech balloon, slightly squarer than an ellipse, with a curved tail to a point."""
    pts = []
    for i in range(48):
        a = i / 48 * math.tau
        c, s = math.cos(a), math.sin(a)
        pts.append((cx + math.copysign(abs(c) ** .86, c) * rx, cy + math.copysign(abs(s) ** .86, s) * ry))
    if tail:
        a = math.atan2((tail[1] - cy) / ry, (tail[0] - cx) / rx) % math.tau
        k = round(a / math.tau * 48)
        pts = pts[(k + 2) % 48:] + pts[:(k + 2) % 48]
        pts = pts[:-3] + [tail]
    return shape(poly(pts), fill, w)


# ---------- the page and its clock ----------
def pct(t):
    return f'{round(t * 100, 2):g}%'


class Page:
    """One SVG. T is the loop in seconds. Without animation the page shows its finished state."""

    def __init__(self, w, h, title, T=16, start=0):
        self.start = start  # where in the story the first round begins, so nobody lands on an empty page
        self.w, self.h, self.title, self.T = w, h, title, T
        self.body, self.styles, self.frames, self.defs, self.k = [], [], [], [], 0
        for i, (gap, r) in enumerate([(7, 1.25), (6, 1.75), (5, 2.1)], 1):
            self.defs.append(f'<pattern id="t{i}" width="{gap}" height="{gap}" patternUnits="userSpaceOnUse" '
                             f'patternTransform="rotate(45)"><circle cx="{gap / 2}" cy="{gap / 2}" r="{r}" fill="{INK}"/></pattern>')

    def add(self, *p):
        self.body += p

    def id(self):
        self.k += 1
        return f'a{self.k}'

    def clip(self, d):
        i = self.id()
        self.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
        return f' clip-path="url(#{i})"'

    def track(self, stops, ease='linear', rest=None, origin=None, dur=None, delay=0):
        """stops: [(second, css declarations)]. rest is the still pose (default: the last stop)."""
        i, T = self.id(), dur or self.T
        self.frames.append(f'@keyframes {i}{{' + ''.join(f'{pct(t / T)}{{{v}}}' for t, v in stops) + '}')
        o = f'transform-origin:{origin[0]}px {origin[1]}px;' if origin else ''
        delay = delay if dur else -self.start
        dl = f' {delay:g}s' if delay else ''
        self.styles.append(f'.{i}{{{o}{stops[-1][1] if rest is None else rest};animation:{i} {T:g}s {ease}{dl} infinite}}')
        return i

    def slam(self, t, at, scale=2.2, rot=-8):
        """Arrives huge, lands hard, settles."""
        s = 'opacity:{};transform:scale({}) rotate({}deg)'.format
        return self.track([(0, s(0, scale, rot)), (t, s(0, scale, rot)), (t + .04, s(1, scale, rot)), (t + .2, s(1, .92, rot * -.2)),
                           (t + .3, s(1, 1.05, 0)), (t + .4, s(1, 1, 0)), (self.T, s(1, 1, 0))], origin=at)

    def pop(self, t, at):
        s = 'opacity:{};transform:scale({})'.format
        return self.track([(0, s(0, .3)), (t, s(0, .3)), (t + .02, s(1, .3)), (t + .14, s(1, 1.12)), (t + .24, s(1, 1)),
                           (self.T, s(1, 1))], origin=at)

    def appear(self, t, until=None):
        st = [(0, 'opacity:0'), (t, 'opacity:0'), (t + .01, 'opacity:1')] if t else [(0, 'opacity:1')]
        if until:
            st += [(until, 'opacity:1'), (until + .01, 'opacity:0')]
        return self.track(st + [(self.T, 'opacity:0' if until else 'opacity:1')])

    def slide(self, t, dx, dy, d=.22):
        s = 'transform:translate({}px,{}px)'.format
        return self.track([(0, s(dx, dy)), (t, s(dx, dy)), (t + d, s(-dx * .015, -dy * .015)), (t + d + .1, s(0, 0)), (self.T, s(0, 0))])

    def loop(self, dur, stops, origin=None, ease='ease-in-out', delay=0, rest=''):
        """A small endless motion: stops as (fraction, css)."""
        return self.track([(f * dur, v) for f, v in stops], ease, rest or stops[0][1], origin, dur, delay)

    def boil(self, variants, dur=.36):
        """Flip between redrawn versions of the same lines, like hand-inked frames.
        Never faster than two changes a second: high-contrast flicker is a seizure risk."""
        m, out = len(variants), ''
        dur = max(dur, .5 * m)
        for i, v in enumerate(variants):
            st = [(0, f'opacity:{int(i == 0)}')]
            if i:
                st.append((i / m * dur, 'opacity:1'))
            if i < m - 1:
                st.append(((i + 1) / m * dur, 'opacity:0'))
            out += g(v, self.track(st, 'step-end', f'opacity:{int(i == 0)}', dur=dur))
        return out

    def panel(self, pts, inner, cls='', w=5, fill=PAPER):
        d = poly(pts)
        return g(shape(d, fill) + g(inner, extra=self.clip(d)) + shape(d, 'none', w), cls)

    def save(self, name):
        css = 'g,path,svg{transform-box:view-box}' + ''.join(self.styles) + ''.join(self.frames)
        css += '#still:target~*,#still:target~* *{animation:none!important}'
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" '
             f'aria-labelledby="t"><title id="t">{escape(self.title)}</title><style>{css}</style><g id="still"/>'
             f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>')
        s = re.sub(r'(?<=[ (:,\-"MLQC])0\.(?=\d)', '.', s)
        open(name, 'w', encoding='utf-8', newline='\n').write(s)
        print(f'{name}: {len(s) // 1024} KB')
