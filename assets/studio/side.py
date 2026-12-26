"""Two side stories from before the storefronts: a seizure alert system and a tennis analyst."""
import math

from cover import caption
from hero import *

T = 12


def label(name, sub, x, y, size=30):
    w = max(width(name, size, 'hit', .5), width(sub, 19)) + 28
    return shape(poly([(x, y), (x + w + 12, y), (x + w, y + 70), (x - 12, y + 70)]), INK, 4, PAPER) + text(name, x + 12, y + 33, size, 'hit', 'start', SPOT, .1, .5) + text(sub, x + 8, y + 58, 19, 'say', 'start', PAPER)


def signal(p, x, y, w, h):
    """Sensor trace: quiet, then a storm, then the phone rings."""
    pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    mid, spike = y + 176, 3.4
    rnd, tr = random.Random(5), []
    for i in range(0, 131):
        u = i / 130
        amp = 5 + (62 if .42 < u < .8 else 0) * math.sin((u - .42) / .38 * math.pi) if .42 < u < .8 else 5
        tr.append((x - 10 + u * (w * .74), mid + (amp if i % 2 else -amp) * rnd.uniform(.5, 1)))
    grid = ''.join(rect(x, y + i * 26, w, 1.2, '#3a3a3a') for i in range(20)) + ''.join(rect(x + i * 26, y, 1.2, h, '#3a3a3a') for i in range(24))
    path = 'M' + 'L'.join(f'{n(a)} {n(b)}' for a, b in tr)
    s = 'transform:translateX({}px)'.format
    veil = p.track([(0, s(0)), (.4, s(0)), (5.2, s(w * .76)), (p.T, s(w * .76))])
    trace = f'<path d="{path}" fill="none" stroke="{PAPER}" stroke-width="4.5" stroke-linejoin="round"/>'
    cover = p.clip(poly([(x, mid - 90), (x + w * .73, mid - 90), (x + w * .73, mid + 90), (x, mid + 90)]))
    dark = shape(poly(pts), INK) + grid + rect(x, mid - 86, w, 172, INK) + trace + g(g(rect(x - 8, mid - 86, w, 172, INK) + circ(x - 8, mid, 9, SPOT), veil), extra=cover)
    cx, cy, ring = x + w - 82, y + 160, 5.3
    buzz = p.loop(.4, [(0, 'transform:rotate(-3deg)'), (.5, 'transform:rotate(3deg)'), (1, 'transform:rotate(-3deg)')], (cx, cy))
    phone = (rect(cx - 50, cy - 92, 100, 184, PAPER, 5, 16) + rect(cx - 41, cy - 78, 82, 152, SPOT, 3, 6) + shape(f'M{cx} {cy - 52}l31 56h-62z', INK, 6)
             + rect(cx - 4, cy - 34, 8, 20, PAPER, r=2) + circ(cx, cy - 6, 4.6, PAPER) + text('ALERT', cx, cy + 42, 27, 'hit') + rect(cx - 26, cy + 52, 52, 7, INK, r=3))
    waves = focus(cx, cy, 108, 420, 46, 3, .03, fill=PAPER)  # held still on purpose: no flicker next to a seizure story
    s2 = 'opacity:{};transform:translateY({}px)'.format
    rise = p.track([(0, s2(0, 260)), (ring, s2(0, 260)), (ring + .01, s2(1, 260)), (ring + .25, s2(1, -8)), (ring + .35, s2(1, 0)), (p.T, s2(1, 0))])
    bz = g(g(text('BZZT!', cx - 112, cy - 52, 46, 'hit', fill=PAPER, edge=12, edgec=INK, slant=.15), at=f'rotate(-14 {cx - 112} {cy - 60})'), p.slam(ring + .4, (cx - 112, cy - 60), 2, 10))
    return p.panel(pts, dark + g(waves, p.appear(ring + .2)) + g(g(phone, buzz), rise) + bz + label('SEIZURE ALERT SYSTEM', 'MUSCLE SENSOR TO PHONE, 95% ACCURACY', x + 24, y + h - 88))


def player(x, y, k, flip=1, back=False):
    """A tiny court figure, racket out."""
    body = (ink(([(0, -40), (2, -20), (0, 0)], 17, 'flat'), ([(0, -2), (-12, 18), (-16, 38)], 9, 'flat'), ([(0, -2), (12, 16), (20, 36)], 9, 'flat'), ([(0, -34), (16, -26), (30, -36)], 7, 'flat'), ([(-2, -34), (-16, -22), (-10, -12)], 7, 'flat'))
            + circ(0, -54, 10, PAPER, 3) + shape('M-11-54Q-12-68 0-67Q12-67 11-55Q0-62-11-54z', INK) + circ(42, -50, 11, PAPER, 3.5, 14) + ink(([(30, -36), (36, -40)], 4, 'flat'), ([(34, -50), (50, -50)], 1.5, 'flat'), ([(42, -62), (42, -38)], 1.5, 'flat')))
    return g(body, at=f'translate({n(x)} {n(y)}) scale({n(k * flip)} {n(k)})')


def tennis(p, x, y, w, h):
    pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    cx, top, bot = x + w * .40, y + 120, y + h - 112
    a, b = 108, 176
    court = shape(poly([(cx - a, top), (cx + a, top), (cx + b, bot), (cx - b, bot)]), SPOT, 5, PAPER)
    my = top + (bot - top) * .4
    m = a + (b - a) * .4
    lines = ''.join(f'<path d="{d}" stroke="{PAPER}" stroke-width="4" fill="none"/>' for d in (f'M{n(cx - a * .74)} {n(top)}L{n(cx - b * .74)} {n(bot)}', f'M{n(cx + a * .74)} {n(top)}L{n(cx + b * .74)} {n(bot)}', f'M{n(cx - 90)} {n(top + 34)}H{n(cx + 90)}', f'M{n(cx - 116)} {n(bot - 62)}H{n(cx + 116)}', f'M{n(cx)} {n(top + 34)}V{n(bot - 62)}'))
    net = shape(poly([(cx - m - 12, my - 22), (cx + m + 12, my - 22), (cx + m + 12, my + 4), (cx - m - 12, my + 4)]), PAPER, 0) + shape(poly([(cx - m - 12, my - 22), (cx + m + 12, my - 22), (cx + m + 12, my + 4), (cx - m - 12, my + 4)]), 'url(#t3)', 3)
    D = 2.4
    tr = lambda q: f'transform:translate({n(q[0])}px,{n(q[1])}px)'
    far, near = (cx + 60, top - 12), (cx - 96, bot - 52)
    arc = [(far[0] + (near[0] - far[0]) * u, far[1] + (near[1] - far[1]) * u - 70 * math.sin(u * math.pi)) for u in [i / 8 for i in range(9)]]
    far2, near2 = (cx - 40, top - 12), (cx + 100, bot - 52)
    path = arc + [(near[0] + (far2[0] - near[0]) * u, near[1] + (far2[1] - near[1]) * u - 70 * math.sin(u * math.pi)) for u in [i / 8 for i in range(1, 9)]]
    path += [(far2[0] + (near2[0] - far2[0]) * u, far2[1] + (near2[1] - far2[1]) * u - 70 * math.sin(u * math.pi)) for u in [i / 8 for i in range(1, 9)]]
    path += [(near2[0] + (far[0] - near2[0]) * u, near2[1] + (far[1] - near2[1]) * u - 70 * math.sin(u * math.pi)) for u in [i / 8 for i in range(1, 9)]]
    N = len(path) - 1
    fly = p.loop(D * 2, [(i / N, tr(q)) for i, q in enumerate(path)], ease='linear')
    box = lambda bw, bh, t, up=True: f'<rect x="{-bw / 2}" y="{-bh / 2}" width="{bw}" height="{bh}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-dasharray="12 6"/>' + (lambda tw: rect(-bw / 2 - 2, -bh / 2 - 20, tw, 20, INK) + text(t, -bw / 2 + 4, -bh / 2 - 5, 15, 'hit', 'start', PAPER, 0, .6))(width(t, 15, 'hit', .6) + 12)
    ball = g(circ(0, 0, 8, PAPER, 3.5) + box(32, 32, 'BALL'), fly)
    f_, n_ = [(0, (far[0] - 26, top)), (.4, (far2[0] - 26, top)), (.55, (far2[0] - 26, top)), (.95, (far[0] - 26, top)), (1, (far[0] - 26, top))], [(0, (near2[0] - 40, bot - 24)), (.2, (near[0] - 40, bot - 24)), (.35, (near[0] - 40, bot - 24)), (.7, (near2[0] - 40, bot - 24)), (1, (near2[0] - 40, bot - 24))]
    p1 = g(player(0, 0, .82) + g(box(92, 108, 'PLAYER 2'), at='translate(12 -14)'), p.loop(D * 2, [(q, tr(v)) for q, v in f_]))
    p2 = g(player(0, 0, 1.05) + g(box(114, 130, 'PLAYER 1'), at='translate(17 -17)'), p.loop(D * 2, [(q, tr(v)) for q, v in n_]))
    mx, my2, mw, mh = x + w - 110, y + 26, 84, 146
    mini = (rect(mx + 6, my2 + 7, mw, mh, INK) + rect(mx, my2, mw, mh, PAPER, 4) + rect(mx + 14, my2 + 16, mw - 28, mh - 32, 'none', 2.5) + ink(([(mx + 8, my2 + mh / 2), (mx + mw - 8, my2 + mh / 2)], 3, 'flat')))
    px = lambda q: (mx + mw / 2 + (q[0] - cx) / 186 * 36, my2 + 16 + (q[1] - top) / (bot - top) * (mh - 32))
    flat = [far, near, far2, near2, far]
    dot = lambda stops, c, r: g(circ(0, 0, r, c, 2.5), p.loop(D * 2, [(q, tr(px(v))) for q, v in stops], ease='linear'))
    mini += dot([(q, (v[0] + 26, v[1])) for q, v in f_], INK, 5) + dot([(q, (v[0] + 40, v[1] + 10)) for q, v in n_], INK, 5) + dot([(i / 4, v) for i, v in enumerate(flat)], SPOT, 4.5)
    return p.panel(pts, shape(poly(pts), PAPER) + shape(poly(pts), 'url(#t2)') + court + lines + p1 + net + p2 + ball + mini + label('TENNIS ANALYSIS', 'FINDS PLAYERS, BALL AND COURT', x + 24, y + h - 88))


DESC = ('Two manga side stories. Seizure alert system: a muscle sensor trace turns violent and a phone buzzes with an alert. '
        'Tennis analysis: two players rally while detection boxes follow the players and the ball, mirrored on a mini court.')

if __name__ == '__main__':
    p = Page(1000, 420, DESC, T, 2.4)
    p.add(rect(1, 1, 998, 418, PAPER, 0, 10), signal(p, 507, 14, 479, 392), tennis(p, 14, 14, 479, 392))
    p.save('../side.svg')
    p = Page(507, 826, DESC, T, 2.4)
    p.add(rect(1, 1, 505, 824, PAPER, 0, 10), signal(p, 14, 14, 479, 392), tennis(p, 14, 420, 479, 392))
    p.save('../side-small.svg')
