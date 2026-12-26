"""Two side stories from before the storefronts, six shots each: a seizure alert system and a tennis analyst.
Every step shown is one the project really takes. Nothing here flashes: one of the stories is about seizures."""
import math

from cover import caption, sfx
from hero import *

T = 30
NIGHT, STORM, CHAIN, RING, RUN, CARE = 0, 4.4, 9.2, 14, 18.4, 22.6
SERVE, RALLY, LOCK, TRACK, SMASH, DATA = 0, 3.8, 8.2, 12.8, 17.4, 20.8


def label(name, sub, x, y, size=30):
    w = max(width(name, size, 'hit', .5), width(sub, 19)) + 28
    return shape(poly([(x, y), (x + w + 12, y), (x + w, y + 70), (x - 12, y + 70)]), INK, 4, PAPER) + text(name, x + 12, y + 33, size, 'hit', 'start', SPOT, .1, .5) + text(sub, x + 8, y + 58, 19, 'say', 'start', PAPER)


def shots(p, x, y, w, h, cuts):
    """Full-panel shots, one after another. The picture pushes in slowly; the words stay put."""
    out = ''
    for i, (t, (art, words)) in enumerate(cuts):
        end = cuts[i + 1][0] if i < len(cuts) - 1 else None
        z = 'transform:scale({})'.format
        push = p.track([(0, z(1))] + ([(t, z(1))] if t else []) + [(end or p.T, z(1.06))] + ([(p.T, z(1.06))] if end else []), rest=z(1), origin=(x + w / 2, y + h * .42))
        out += g(g(art, push) + words, p.appear(t, end))
    return out


def figure(limbs, head=None, r=20):
    """A person in solid ink with a white edge."""
    cap = lambda q, c: f'M{n(q[0] - c)} {n(q[1])}a{n(c)} {n(c)} 0 1 0 {n(2 * c)} 0a{n(c)} {n(c)} 0 1 0 {n(-2 * c)} 0z'      # round joints
    d = ''.join(stroke(*l) + cap(l[0][0], l[1] / 2) + cap(l[0][-1], l[1] / 2) for l in limbs)
    top = circ(*head, r, INK, 5.5, stroke=PAPER) if head else ''
    return shape(d, INK, 11, PAPER) + top + shape(d, INK) + (circ(*head, r, INK) if head else '')


def line_in(p, words, x, y, t, fill=PAPER, col=INK, size=21, anchor='start'):
    return g(caption(words, x, y, size, fill, col, anchor=anchor), p.pop(t, (x + 40, y + 20)))


def bedroom(p, x, y, night):
    """The same room twice: asleep at night, and safe in the morning."""
    wall, sky = (INK, '#2b2b2b') if night else (PAPER, SPOT)
    out = rect(x, y, 479, 392, wall) + ('' if night else rect(x, y, 479, 392, 'url(#t1)'))
    wx, wy = x + 36, y + 46
    out += rect(wx, wy, 104, 100, sky, 6, 0, PAPER if night else INK)
    out += (circ(wx + 66, wy + 36, 19, SPOT) + circ(wx + 75, wy + 30, 16, sky) + ''.join(circ(wx + a, wy + b, 1.8, PAPER) for a, b in ((18, 20), (34, 62), (20, 82), (84, 78)))) if night else (focus(wx + 52, wy + 100, 44, 130, 26, 4, .05, fill=PAPER) if 0 else '') + shape(f'M{n(wx + 14)} {n(wy + 97)}A38 38 0 0 1 {n(wx + 90)} {n(wy + 97)}z', PAPER, 4)
    out += ink(([(wx + 52, wy), (wx + 52, wy + 100)], 5, 'flat'), ([(wx, wy + 50), (wx + 104, wy + 50)], 5, 'flat'), fill=PAPER if night else INK)
    e = PAPER if night else INK
    bed = rect(x + 126, y + 236, 360, 60, '#3a3a3a' if night else '#cfcfcf', 4, 4, e) + rect(x + 112, y + 158, 16, 160, INK, 4, 4, e)
    pillow = shape(poly(curve([(x + 134, y + 222), (x + 140, y + 200), (x + 190, y + 194), (x + 236, y + 204), (x + 240, y + 230), (x + 190, y + 240), (x + 140, y + 238)], 5, True)), PAPER, 4)
    face = shape(poly(curve([(x + 166, y + 212), (x + 170, y + 184), (x + 196, y + 172), (x + 222, y + 178), (x + 232, y + 190), (x + 243, y + 194), (x + 236, y + 204), (x + 240, y + 214), (x + 224, y + 226), (x + 190, y + 230)], 5, True)), PAPER, 4)
    hair_ = shape(poly(curve([(x + 160, y + 220), (x + 156, y + 190), (x + 172, y + 166), (x + 200, y + 160), (x + 222, y + 172), (x + 204, y + 184), (x + 192, y + 202), (x + 186, y + 226)], 5, True)), INK, 4, PAPER if night else INK)
    eye_ = ink(([(x + 212, y + 196), (x + 219, y + 201), (x + 228, y + 199)], 4, 'both'), ([(x + 226, y + 214), (x + 233, y + 215), (x + 237, y + 212)], 3, 'both'))
    quilt = shape(poly(curve([(x + 214, y + 262), (x + 226, y + 232), (x + 262, y + 212), (x + 330, y + 204), (x + 400, y + 212), (x + 500, y + 200)], 6) + [(x + 500, y + 300), (x + 206, y + 300)]), PAPER, 4) + ink(([(x + 262, y + 236), (x + 250, y + 266), (x + 256, y + 298)], 4, 'both'), ([(x + 344, y + 228), (x + 336, y + 262), (x + 346, y + 298)], 4, 'both'), ([(x + 430, y + 224), (x + 418, y + 262), (x + 426, y + 298)], 4, 'both'))
    quilt += shape(poly([(x + 206, y + 300), (x + 214, y + 272), (x + 500, y + 262), (x + 500, y + 300)]), 'url(#t2)')
    arm = shape(stroke([(x + 240, y + 236), (x + 284, y + 214), (x + 338, y + 220)], 26, 'flat'), PAPER, 4) + circ(x + 344, y + 221, 14, PAPER, 4) + ink(([(x + 330, y + 214), (x + 338, y + 220), (x + 332, y + 228)], 3, 'both'))
    band = shape(poly([(x + 276, y + 200), (x + 300, y + 200), (x + 302, y + 232), (x + 280, y + 232)]), SPOT, 4) + circ(x + 289, y + 215, 5, INK)
    if night:                                                 # the sensor is the only thing awake
        glow = p.loop(2.4, [(0, 'opacity:0;transform:scale(.6)'), (.35, 'opacity:1;transform:scale(1)'), (1, 'opacity:0;transform:scale(1.5)')], (x + 289, y + 215), rest='opacity:1')
        band += g(''.join(f'<path d="M{n(x + 289 - q)} {n(y + 196)}A{q} {q} 0 0 1 {n(x + 289 + q)} {n(y + 196)}" fill="none" stroke="{SPOT}" stroke-width="4.5"/>' for q in (18, 30)), glow)
    breath = p.loop(4, [(0, 'transform:translateY(0)'), (.5, 'transform:translateY(-3px)'), (1, 'transform:translateY(0)')])
    return out + bed + pillow + face + hair_ + eye_ + g(quilt + arm + band, breath)


def night(p, x, y):
    s = 'opacity:{};transform:translate({}px,{}px)'.format
    zz = ''.join(g(text('Z', x + 250 + i * 20, y + 168 - i * 24, 22 + i * 7, 'hit', fill=PAPER, slant=.1), p.loop(3.2, [(0, s(0, 0, 8)), (.3, s(1, 0, 0)), (.7, s(1, 4, -6)), (1, s(0, 8, -14))], delay=-.7 * i, rest='opacity:1')) for i in range(3))
    return bedroom(p, x, y, True) + zz, line_in(p, '2:14 A.M.\nEVERYONE IS ASLEEP.', x + 172, y + 22, .3)


def storm(p, x, y):
    """The muscle trace: quiet, and then not."""
    w, h, mid = 479, 392, y + 176
    rnd, tr = random.Random(5), []
    for i in range(0, 131):
        u = i / 130
        amp = 6 + (92 * math.sin((u - .4) / .6 * math.pi * .72) if u > .4 else 0)
        tr.append((x - 10 + u * (w + 10), mid + (amp if i % 2 else -amp) * rnd.uniform(.5, 1)))
    grid = ''.join(rect(x, y + i * 26, w, 1.2, '#3a3a3a') for i in range(20)) + ''.join(rect(x + i * 26, y, 1.2, h, '#3a3a3a') for i in range(24))
    s = 'transform:translateX({}px)'.format
    veil = p.track([(0, s(0)), (STORM + .3, s(0)), (STORM + 1.9, s(w * .4)), (CHAIN - .5, s(w + 30)), (p.T, s(w + 30))])
    path = 'M' + 'L'.join(f'{n(a)} {n(b)}' for a, b in tr)
    trace = f'<path d="{path}" fill="none" stroke="{PAPER}" stroke-width="4.5" stroke-linejoin="round"/>'
    rows = ''.join(rect(x + i * 26, mid - 112, 1.2, 224, '#3a3a3a') for i in range(24))
    return (rect(x, y, w, h, INK) + grid + rect(x, mid - 112, w, 224, INK) + rows + trace + g(rect(x - 8, mid - 114, w + 20, 228, INK) + circ(x - 8, mid, 10, SPOT, 4, stroke=PAPER), veil),
            line_in(p, 'THE SENSOR IS NOT.', x + 22, y + 22, STORM + .3, SPOT))


def chain(p, x, y):
    """Sensor to server to verdict, the way the data really travels."""
    t, my = CHAIN, y + 128
    out = rect(x, y, 479, 392, INK) + rush(x - 20, y + 30, 520, 260, 22, 12, 0, '#3d3d3d', 7)
    xs = (x + 88, x + 238, x + 390)
    out += rect(xs[0], my - 3, xs[2] - xs[0], 6, '#777')
    s = 'transform:translateX({}px)'.format
    d = xs[1] - xs[0]
    go = p.track([(0, s(0)), (t + .7, s(0)), (t + 1.05, s(d)), (t + 1.6, s(d)), (t + 1.95, s(xs[2] - xs[0])), (p.T, s(xs[2] - xs[0]))], 'ease-in')
    out += g(ink(([(xs[0] - 70, my), (xs[0] - 20, my - 1), (xs[0], my)], 12, 'in'), fill=SPOT) + circ(xs[0], my, 11, SPOT, 4), go)
    chip = ''.join(rect(-42, -26 + i * 15, 84, 7, PAPER) + rect(-26 + i * 15, -42, 7, 84, PAPER) for i in range(4)) + rect(-34, -34, 68, 68, INK, 4, 5, PAPER) + rect(-20, -20, 40, 40, SPOT, 0, 3) + circ(-24, -24, 3, PAPER)
    hub = circ(0, 0, 40, INK, 4, stroke=PAPER) + circ(0, 6, 7, SPOT) + ''.join(f'<path d="M{-q} {6 - q * .55:.1f}A{q * 1.15:.1f} {q * 1.15:.1f} 0 0 1 {q} {6 - q * .55:.1f}" fill="none" stroke="{PAPER}" stroke-width="5"/>' for q in (13, 24))
    cols = [(-24, (-16, 16)), (0, (-24, 0, 24)), (24, (-12, 12))]
    net = circ(0, 0, 44, INK, 4, stroke=PAPER) + ''.join(f'<path d="M{a} {b}L{c} {e}" stroke="{PAPER}" stroke-width="1.8"/>' for (a, bs), (c, es) in zip(cols, cols[1:]) for b in bs for e in es) + ''.join(circ(a, b, 6.5, SPOT, 0) for a, bs in cols for b in bs)
    for i, (art, name, q) in enumerate(((chip, 'ESP32', .3), (hub, 'MQTT', 1.05), (net, 'LSTM MODEL', 1.95))):
        out += g(g(art, at=f'translate({n(xs[i])} {n(my)})') + text(name, xs[i], my + 72, 24, 'hit', fill=PAPER, track=1), p.pop(t + q, (xs[i], my)))
    return out, line_in(p, 'IN REAL TIME...', x + 22, y + 22, t + .3) + g(g(rect(-168, -34, 336, 62, SPOT, 5, 3, PAPER) + text('SEIZURE DETECTED', 0, 14, 42, 'hit', slant=.1, track=1), at=f'translate({n(x + 240)} {n(y + 254)}) rotate(-3) scale(.94)'), p.slam(t + 2.7, (x + 240, y + 262), 2.2, 6))


def alert(big=True):
    """What the caregiver's phone shows."""
    out = rect(-56, -98, 124, 214, INK, r=18) + rect(-62, -108, 124, 216, PAPER, 5, 18) + rect(-51, -92, 102, 180, SPOT, 3, 7) + shape('M0-70L38 0H-38z', INK, 7) + rect(-4.5, -48, 9, 25, PAPER, r=2) + circ(0, -12, 5.4, PAPER)
    return out + (text('ALERT', 0, 40, 34, 'hit') + rect(-32, 54, 64, 8, INK, r=4) + rect(-20, 68, 40, 6, INK, r=3) if big else '')


def ring(p, x, y):
    """Held still behind the phones on purpose: no flicker next to a seizure story."""
    t, cx, cy = RING, x + 240, y + 178
    out = rect(x, y, 479, 392, INK) + focus(cx, cy, 170, 460, 60, 3, .03, fill=PAPER)
    s = 'transform:translateY({}px)'.format
    for i, (dx, dy, k, rot, q) in enumerate(((-142, 26, .74, -13, .75), (142, 26, .74, 13, 1.1), (0, 0, 1.06, 0, .1))):
        up = p.track([(0, s(360)), (t + q, s(360)), (t + q + .24, s(-10)), (t + q + .34, s(0)), (p.T, s(0))])
        buzz = p.loop(.5, [(0, 'transform:rotate(-2.4deg)'), (.5, 'transform:rotate(2.4deg)'), (1, 'transform:rotate(-2.4deg)')], (cx + dx, cy + dy), delay=-.13 * i)
        out += g(g(g(alert(), at=f'translate({n(cx + dx)} {n(cy + dy)}) rotate({rot}) scale({k})'), buzz), up)
    for words, dx, dy, rot, q in (('BZZT!', -150, -100, -14, .5), ('BZZT!', 152, -104, 12, 1.4)):
        out += g(g(text(words, cx + dx, cy + dy, 50, 'hit', fill=PAPER, edge=13, edgec=INK, slant=.15), at=f'rotate({rot} {n(cx + dx)} {n(cy + dy)})'), p.slam(t + q, (cx + dx, cy + dy), 2, 10))
    return out, line_in(p, 'EVERY CAREGIVER. AT ONCE.', x + 240, y + 254, t + 1.9, anchor='middle')


def run(p, x, y):
    t = RUN
    out = rect(x, y, 479, 392, PAPER) + rect(x, y, 479, 392, 'url(#t1)') + rush(x - 20, y + 70, 520, 230, 34, 6, 0, INK, 7)
    poses = [figure([([(0, 0), (-14, -46), (-20, -88)], 40, 'flat'), ([(-20, -84), (-32, -112)], 16, 'flat'), ([(0, -4), (-44, 14), (-58, 70)], 23, 'flat'), ([(0, -4), (30, 38), (84, 30)], 23, 'flat'), ([(-18, -80), (-56, -58), (-86, -88)], 15, 'flat'), ([(-18, -80), (26, -66), (34, -28)], 15, 'flat')], (-34, -124), 21),
             figure([([(0, -6), (-14, -52), (-20, -94)], 40, 'flat'), ([(-20, -90), (-32, -118)], 16, 'flat'), ([(0, -10), (-20, 28), (-4, 74)], 23, 'flat'), ([(0, -10), (-6, 34), (44, 58)], 23, 'flat'), ([(-18, -86), (8, -56), (-30, -40)], 15, 'flat'), ([(-18, -86), (-26, -52), (-60, -58)], 15, 'flat')], (-34, -130), 21)]
    s = 'transform:translateX({}px)'.format
    dash = p.track([(0, s(330)), (t, s(330)), (t + .5, s(20)), (CARE, s(-40)), (p.T, s(-40))], 'ease-out')
    out += g(g(p.boil(poses, 1), at=f'translate({n(x + 150)} {n(y + 230)}) scale(.92)'), dash)
    # the app: where the patient is, and what to do
    screen_ = rect(-62, -118, 136, 244, INK, r=18) + rect(-70, -126, 136, 244, PAPER, 5, 18) + rect(-59, -110, 114, 118, '#dcdcdc', 3, 6)
    screen_ += ink(([(-59, -70), (-10, -62), (55, -84)], 9, 'flat'), ([(-24, -108), (-14, -60), (-30, 6)], 9, 'flat'), ([(-14, -34), (20, -30), (55, -36)], 7, 'flat'), ([(26, -108), (22, -72), (30, 6)], 6, 'flat'), fill=PAPER)
    pin = shape('M18-34C-6-64-4-94 18-94S42-64 18-34z', SPOT, 5) + circ(18, -72, 8, INK)
    drop = p.track([(0, 'transform:translateY(-150px);opacity:0'), (t + 1.0, 'transform:translateY(-150px);opacity:0'), (t + 1.02, 'transform:translateY(-150px);opacity:1'), (t + 1.2, 'transform:translateY(5px);opacity:1'), (t + 1.3, 'transform:translateY(0);opacity:1'), (p.T, 'transform:translateY(0);opacity:1')])
    steps = ''.join(g(circ(-48, 28 + i * 24, 8, SPOT, 3) + text(str(i + 1), -48, 33 + i * 24, 13, 'hit') + rect(-34, 24 + i * 24, (78, 62, 70)[i], 8, INK, r=4), p.pop(t + 1.7 + i * .25, (-40, 28 + i * 24))) for i in range(3))
    out += g(g(screen_ + g(pin, drop) + steps, at=f'translate({n(x + 366)} {n(y + 168)}) rotate(5) scale(1.02)'), p.slide(t + .35, 260, 0))
    return out, line_in(p, 'WHERE TO GO.\nWHAT TO DO.', x + 22, y + 22, t + .9)


def care(p, x, y):
    t = CARE
    him = (shape(poly(curve([(x + 372, y + 300), (x + 362, y + 220), (x + 380, y + 164), (x + 420, y + 146), (x + 462, y + 160), (x + 490, y + 210), (x + 496, y + 300)], 6)), INK, 5, PAPER)
           + shape(stroke([(x + 402, y + 176), (x + 374, y + 212), (x + 348, y + 214)], 22, 'flat'), INK, 5, PAPER) + circ(x + 344, y + 213, 12, PAPER, 4)
           + shape(poly(curve([(x + 378, y + 112), (x + 370, y + 124), (x + 377, y + 129), (x + 380, y + 146), (x + 404, y + 154), (x + 428, y + 140), (x + 430, y + 104), (x + 396, y + 92)], 5, True)), PAPER, 4.5)
           + shape(poly(curve([(x + 378, y + 108), (x + 376, y + 84), (x + 400, y + 66), (x + 434, y + 72), (x + 448, y + 102), (x + 438, y + 142), (x + 424, y + 146), (x + 418, y + 118), (x + 404, y + 104)], 5, True)), INK, 4)
           + ink(([(x + 383, y + 118), (x + 390, y + 123), (x + 398, y + 119)], 4, 'both'), ([(x + 381, y + 138), (x + 388, y + 142), (x + 396, y + 139)], 3.5, 'both')))
    s = 'transform:translateX({}px)'.format
    come = p.track([(0, s(170)), (t + .3, s(170)), (t + 1.3, s(0)), (p.T, s(0))], 'ease-out')
    return bedroom(p, x, y, False) + g(him, come), line_in(p, 'SOMEBODY CAME.', x + 156, y + 18, t + 1.9, INK, PAPER, 26)


def signal(p, x, y, w, h):
    pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    film = shots(p, x, y, w, h, [(NIGHT, night(p, x, y)), (STORM, storm(p, x, y)), (CHAIN, chain(p, x, y)), (RING, ring(p, x, y)), (RUN, run(p, x, y)), (CARE, care(p, x, y))])
    return p.panel(pts, film + label('SEIZURE ALERT SYSTEM', 'MUSCLE SENSOR TO PHONE, 95% ACCURACY', x + 24, y + h - 88))


def player(x, y, k, flip=1, back=False):
    """A tiny court figure, racket out."""
    body = (ink(([(0, -40), (2, -20), (0, 0)], 17, 'flat'), ([(0, -2), (-12, 18), (-16, 38)], 9, 'flat'), ([(0, -2), (12, 16), (20, 36)], 9, 'flat'), ([(0, -34), (16, -26), (30, -36)], 7, 'flat'), ([(-2, -34), (-16, -22), (-10, -12)], 7, 'flat'))
            + circ(0, -54, 10, PAPER, 3) + shape('M-11-54Q-12-68 0-67Q12-67 11-55Q0-62-11-54z', INK) + circ(42, -50, 11, PAPER, 3.5, 14) + ink(([(30, -36), (36, -40)], 4, 'flat'), ([(34, -50), (50, -50)], 1.5, 'flat'), ([(42, -62), (42, -38)], 1.5, 'flat')))
    return g(body, at=f'translate({n(x)} {n(y)}) scale({n(k * flip)} {n(k)})')


def court_view(p, x, y, w, h, mode='data'):
    """The court. 'plain' is what a person sees, 'lock' is one frozen frame, 'data' is the finished analysis."""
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
    f_, n_ = [(0, (far[0] - 26, top)), (.4, (far2[0] - 26, top)), (.55, (far2[0] - 26, top)), (.95, (far[0] - 26, top)), (1, (far[0] - 26, top))], [(0, (near2[0] - 40, bot - 24)), (.2, (near[0] - 40, bot - 24)), (.35, (near[0] - 40, bot - 24)), (.7, (near2[0] - 40, bot - 24)), (1, (near2[0] - 40, bot - 24))]
    base = shape(poly(pts), PAPER) + shape(poly(pts), 'url(#t2)') + court + lines
    if mode == 'lock':
        t, spot = LOCK, path[5]
        hold = lambda q, art: g(art, at=f'translate({n(q[0])} {n(q[1])})')
        out = base + hold(f_[0][1], player(0, 0, .82)) + net + hold(n_[1][1], player(0, 0, 1.05)) + hold(spot, circ(0, 0, 8, PAPER, 3.5))
        # the court network marks its key points, then the detector closes in on everything that moves
        L = lambda q, u: (cx + q * (a + (b - a) * u), top + (bot - top) * u)
        for i, (q, u) in enumerate([(-1, 0), (1, 0), (-1, 1), (1, 1), (-.74, 0), (.74, 0), (-.74, 1), (.74, 1), (0, .175), (0, .68)]):
            kx, ky = L(q, u)
            out += g(circ(kx, ky, 7, INK, 3, stroke=PAPER), p.pop(t + .5 + i * .09, (kx, ky)))
        for q, (ox, oy, bw, bh, name), at in ((1.7, (12, -14, 92, 108, 'PLAYER 2'), f_[0][1]), (2.05, (17, -17, 114, 130, 'PLAYER 1'), n_[1][1]), (2.5, (0, 0, 34, 34, 'BALL'), spot)):
            out += g(g(box(bw, bh, name), at=f'translate({n(at[0] + ox)} {n(at[1] + oy)})'), p.slam(t + q, (at[0] + ox, at[1] + oy), 2.6, 0))
        return out, line_in(p, 'NOT FOR\nTHE MODEL.', x + w - 16, y + 22, t + .3, SPOT, INK, anchor='end') + g(g(text('LOCKED ON!', x + w - 112, y + 226, 35, 'hit', fill=PAPER, slant=.15, edge=12, edgec=INK), at=f'rotate(-8 {n(x + w - 104)} {n(y + 220)})'), p.slam(t + 2.9, (x + w - 104, y + 216), 2.2, 8))
    see = mode == 'data'
    ball = g(circ(0, 0, 8, PAPER, 3.5) + (box(32, 32, 'BALL') if see else ''), fly)
    p1 = g(player(0, 0, .82) + (g(box(92, 108, 'PLAYER 2'), at='translate(12 -14)') if see else ''), p.loop(D * 2, [(q, tr(v)) for q, v in f_]))
    p2 = g(player(0, 0, 1.05) + (g(box(114, 130, 'PLAYER 1'), at='translate(17 -17)') if see else ''), p.loop(D * 2, [(q, tr(v)) for q, v in n_]))
    if not see:
        return base + p1 + net + p2 + ball, line_in(p, 'TOO FAST FOR\nYOUR EYES.', x + w - 16, y + 22, RALLY + .4, anchor='end')
    mx, my2, mw, mh = x + w - 110, y + 26, 84, 146
    mini = (rect(mx + 6, my2 + 7, mw, mh, INK) + rect(mx, my2, mw, mh, PAPER, 4) + rect(mx + 14, my2 + 16, mw - 28, mh - 32, 'none', 2.5) + ink(([(mx + 8, my2 + mh / 2), (mx + mw - 8, my2 + mh / 2)], 3, 'flat')))
    px = lambda q: (mx + mw / 2 + (q[0] - cx) / 186 * 36, my2 + 16 + (q[1] - top) / (bot - top) * (mh - 32))
    flat = [far, near, far2, near2, far]
    dot = lambda stops, c, r: g(circ(0, 0, r, c, 2.5), p.loop(D * 2, [(q, tr(px(v))) for q, v in stops], ease='linear'))
    mini += dot([(q, (v[0] + 26, v[1])) for q, v in f_], INK, 5) + dot([(q, (v[0] + 40, v[1] + 10)) for q, v in n_], INK, 5) + dot([(i / 4, v) for i, v in enumerate(flat)], SPOT, 4.5)
    return base + p1 + net + p2 + ball + mini, line_in(p, 'GAME, SET,\nDATA.', x + w - 26, y + 196, DATA + 1.2, SPOT, INK, anchor='end')


def racket(x, y, rot):
    strings = ink(*[([(i * 9, -24), (i * 9, 24)], 1.8, 'flat', 2) for i in (-2, -1, 0, 1, 2)], *[([(-22, i * 10), (22, i * 10)], 1.8, 'flat', 2) for i in (-2, -1, 0, 1, 2)])
    return g(ink(([(0, 30), (0, 78)], 11, 'flat')) + circ(0, 0, 26, PAPER, 10, 33, stroke=PAPER) + circ(0, 0, 25, PAPER, 6, 32) + strings, at=f'translate({x} {y}) rotate({rot})')


def serve(p, x, y):
    t, ox, oy = SERVE, x + 214, y + 236
    out = rect(x, y, 479, 392, SPOT) + focus(x + 290, y + 60, 80, 560, 70, 8, .03)
    still = figure([([(0, 0), (-16, 46), (-40, 96)], 25, 'flat'), ([(0, 0), (26, 44), (22, 98)], 25, 'flat'), ([(0, 6), (-6, -42), (-2, -84)], 42, 'flat'), ([(0, -80), (8, -106)], 16, 'flat'), ([(0, -80), (40, -112), (58, -152)], 14, 'flat')], (10, -114), 20)
    cap_ = shape('M-10-116Q-8-138 12-136Q30-132 31-116L48-112L30-108Q10-118-10-116z', PAPER, 3.5)
    swing = p.track([(0, 'transform:rotate(-30deg)'), (t + 1.5, 'transform:rotate(-44deg)'), (t + 1.72, 'transform:rotate(62deg)'), (t + 2.1, 'transform:rotate(78deg)'), (p.T, 'transform:rotate(78deg)')], origin=(-4, -78))
    arm = g(racket(-66, -186, -14) + figure([([(-4, -78), (-40, -92), (-50, -124)], 15, 'flat')]), swing)
    s = 'transform:translate({}px,{}px)'.format
    fly = p.track([(0, s(62, -160)), (t + .3, s(62, -160)), (t + 1.0, s(66, -214)), (t + 1.62, s(58, -186)), (t + 1.9, s(400, -60)), (p.T, s(400, -60))])
    ball = g(circ(0, 0, 12, PAPER, 4) + ink(([(-8, -8), (-3, 0), (-8, 8)], 2.4, 'both')), fly)
    return out + g(arm + still + cap_ + ball, at=f'translate({n(ox)} {n(oy)}) scale(.98)'), sfx(p, 'THWACK!', x + 350, y + 160, 52, t + 1.72, PAPER, -10)


def board(p, x, y):
    """Mini court and speed board: what comes out of the video."""
    t = TRACK
    out = rect(x, y, 479, 392, INK) + ''.join(rect(x, y + i * 28, 479, 1.2, '#363636') for i in range(14)) + ''.join(rect(x + i * 28, y, 1.2, 392, '#363636') for i in range(18))
    X, Y, W, H = x + 34, y + 26, 158, 256
    out += rect(X, Y, W, H, SPOT, 5, 0, PAPER) + ''.join(f'<path d="{d}" stroke="{PAPER}" stroke-width="3.5" fill="none"/>' for d in (f'M{X + 20} {Y}V{Y + H}M{X + W - 20} {Y}V{Y + H}M{X + 20} {Y + 62}H{X + W - 20}M{X + 20} {Y + H - 62}H{X + W - 20}M{X + W / 2} {Y + 62}V{Y + H - 62}',)) + rect(X - 10, Y + H / 2 - 3, W + 20, 6, INK)
    tr = lambda q: f'transform:translate({n(q[0])}px,{n(q[1])}px)'
    ways = [([(X + 110, Y + 12), (X + 40, Y + 20), (X + 96, Y + 44), (X + 124, Y + 16)], INK, 9), ([(X + 40, Y + H - 14), (X + 122, Y + H - 22), (X + 70, Y + H - 50), (X + 30, Y + H - 18)], INK, 9), ([(X + 108, Y + 20), (X + 44, Y + H - 24), (X + 44, Y + 26), (X + 118, Y + H - 30), (X + 96, Y + 50), (X + 72, Y + H - 56), (X + 122, Y + 22)], PAPER, 7)]
    for way, c, r_ in ways:
        m = len(way) - 1
        for i in range(m):                                    # the trail stays on the court
            (x0, y0), (x1, y1) = way[i], way[i + 1]
            out += g(f'<path d="M{n(x0)} {n(y0)}L{n(x1)} {n(y1)}" stroke="{c}" stroke-width="2.6" stroke-dasharray="7 6"/>', p.appear(t + .4 + (i + .9) / m * 3.6))
        out += g(circ(0, 0, r_, c, 3, stroke=PAPER if c == INK else INK), p.track([(0, tr(way[0]))] + [(t + .4 + i / m * 3.6, tr(q)) for i, q in enumerate(way)] + [(p.T, tr(way[-1]))]))
    gx, gy, R = x + 336, y + 168, 72
    arc = lambda q: (gx + math.cos(q) * R, gy + math.sin(q) * R)
    out += text('BALL SPEED', gx, y + 84, 24, 'hit', fill=PAPER, track=1) + f'<path d="M{n(arc(math.pi)[0])} {n(gy)}A{R} {R} 0 0 1 {n(arc(0)[0])} {n(gy)}" fill="none" stroke="{PAPER}" stroke-width="20"/><path d="M{n(arc(-.9)[0])} {n(arc(-.9)[1])}A{R} {R} 0 0 1 {n(arc(0)[0])} {n(gy)}" fill="none" stroke="{SPOT}" stroke-width="20"/>'
    rr = lambda q: f'transform:rotate({q}deg)'
    needle = p.track([(0, rr(-84)), (t + .4, rr(-84)), (t + 1.0, rr(38)), (t + 1.6, rr(-6)), (t + 2.2, rr(54)), (t + 2.8, rr(16)), (t + 3.6, rr(80)), (p.T, rr(80))], 'ease-in-out', origin=(gx, gy))
    out += g(shape(poly([(gx - 6, gy), (gx, gy - 64), (gx + 6, gy)]), PAPER, 3), needle) + circ(gx, gy, 10, PAPER, 4)
    for i, (name, st) in enumerate((('PLAYER 1', (.3, .82, .5, .95)), ('PLAYER 2', (.7, .35, .9, .6)))):
        yy = y + 206 + i * 38
        z = 'transform:scaleX({})'.format
        out += text(name, x + 224, yy + 18, 20, 'hit', 'start', PAPER, track=.6) + rect(x + 308, yy, 140, 22, '#444') + g(rect(x + 308, yy, 140, 22, SPOT if i else PAPER), p.track([(0, z(.05)), (t + .4, z(.05))] + [(t + 1.2 + k * .85, z(v)) for k, v in enumerate(st)] + [(p.T, z(st[-1]))], 'ease-in-out', origin=(x + 308, yy)))
    return out, line_in(p, 'EVERY STEP. EVERY SHOT.', x + 338, y + 16, t + .3, size=18, anchor='middle')


def smash(p, x, y):
    t, ox, oy = SMASH, x + 196, y + 224
    hit = (x + 300, y + 62)
    out = rect(x, y, 479, 392, PAPER) + focus(*hit, 70, 560, 90, 8, .034)
    body = figure([([(0, 0), (36, 28), (18, 76)], 25, 'flat'), ([(0, 0), (-34, 32), (-78, 22)], 25, 'flat'), ([(0, 6), (-4, -40), (6, -84)], 42, 'flat'), ([(6, -80), (9, -106)], 16, 'flat'), ([(4, -78), (-34, -100), (-62, -84)], 14, 'flat')], (10, -114), 20)
    cap_ = shape('M-10-118Q-6-139 14-136Q31-131 31-115L47-108L29-107Q10-119-10-118z', PAPER, 3.5)
    swing = p.track([(0, 'transform:rotate(-70deg)'), (t + .75, 'transform:rotate(-84deg)'), (t + .95, 'transform:rotate(0deg)'), (t + 1.4, 'transform:rotate(10deg)'), (p.T, 'transform:rotate(10deg)')], origin=(6, -78))
    arm = g(racket(88, -168, 38) + figure([([(6, -78), (34, -104), (48, -118)], 15, 'flat')]), swing)
    s = 'transform:translate({}px,{}px)'.format
    leap = p.track([(0, s(-120, 230)), (t, s(-120, 230)), (t + .6, s(0, -8)), (t + 1.6, s(6, 0)), (SMASH + 3.4, s(14, 26)), (p.T, s(14, 26))], 'ease-out')
    out += g(g(arm + body + cap_, at=f'translate({n(ox)} {n(oy)}) scale(1.08)'), leap)
    out += g(shape(burst(*hit, 76, 62, 15, .34, 4), PAPER, 5), p.slam(t + .93, hit, .2, 18))
    z = 'opacity:{};transform:translate({}px,{}px) scale({})'.format       # and the ball comes straight at the reader
    fly = p.track([(0, z(1, 120, -120, 1)), (t + .2, z(1, 120, -120, 1)), (t + .92, z(1, 0, 0, 1)), (t + 1.9, z(1, 0, 6, 1.15)), (t + 2.9, z(1, -10, 40, 5)), (t + 3.32, z(1, -40, 130, 42)), (p.T, z(1, -40, 130, 42))], 'ease-in', origin=hit)
    ball = g(circ(*hit, 13, SPOT, 3.5) + ink(([(hit[0] - 8, hit[1] - 9), (hit[0] - 3, hit[1]), (hit[0] - 8, hit[1] + 9)], 2.2, 'both'), ([(hit[0] + 8, hit[1] - 9), (hit[0] + 3, hit[1]), (hit[0] + 8, hit[1] + 9)], 2.2, 'both')), fly)
    return out, sfx(p, 'SMASH!', x + 350, y + 222, 72, t + 1.0, SPOT, -9) + ball


def tennis(p, x, y, w, h):
    pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    film = shots(p, x, y, w, h, [(SERVE, serve(p, x, y)), (RALLY, court_view(p, x, y, w, h, 'plain')), (LOCK, court_view(p, x, y, w, h, 'lock')), (TRACK, board(p, x, y)), (SMASH, smash(p, x, y)), (DATA, court_view(p, x, y, w, h))])
    return p.panel(pts, film + label('TENNIS ANALYSIS', 'FINDS PLAYERS, BALL AND COURT', x + 24, y + h - 88))


DESC = ('Two manga side stories. Seizure alert system: at 2:14 in the morning everyone is asleep, but the muscle sensor is not. The trace turns violent, the data runs from an ESP32 through MQTT to an LSTM model, '
        'and every caregiver gets the alert, with where to go and what to do. In the morning light someone sits by the bed: somebody came. '
        'Tennis analysis: a serve too fast for your eyes, but not for the model. It locks on to the players, the ball and the court, and draws every step and shot on a mini court with a speed board. Smash! Game, set, data.')

if __name__ == '__main__':
    p = Page(1000, 420, DESC, T, 1)
    p.add(rect(1, 1, 998, 418, PAPER, 0, 10), signal(p, 507, 14, 479, 392), tennis(p, 14, 14, 479, 392))
    p.save('../side.svg')
    p = Page(507, 826, DESC, T, 1)
    p.add(rect(1, 1, 505, 824, PAPER, 0, 10), signal(p, 14, 14, 479, 392), tennis(p, 14, 420, 479, 392))
    p.save('../side-small.svg')
