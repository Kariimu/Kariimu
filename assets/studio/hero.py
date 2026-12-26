"""The hero: Karim, drawn from life. 'pm' wears the suit, 'dev' wears headphones and a hoodie."""
from ink import *

FACE = 'M-76-30C-79 10-78 46-72 76C-64 108-36 138-15 146Q0 150 15 146C36 138 64 108 72 76C78 46 79 10 76-30C74-96-74-96-76-30z'


def curls(blobs, fill=INK, edge=0, seed=1, marks=2, light='#9a9a9a'):
    """Tight curly hair: overlapping round clumps, each with a couple of loops drawn into it."""
    rnd, d = random.Random(seed), ''
    out = ''.join(circ(x, y, r + edge, PAPER) for x, y, r in blobs) if edge else ''
    out += ''.join(circ(x, y, r, fill) for x, y, r in blobs)
    for x, y, r in blobs:
        for _ in range(marks):
            q, a = r * rnd.uniform(.28, .5), rnd.uniform(0, math.tau)
            cx, cy = x + rnd.uniform(-.4, .4) * r, y + rnd.uniform(-.4, .4) * r
            b = a + rnd.uniform(2.6, 4.4)
            d += f'M{n(cx + q * math.cos(a))} {n(cy + q * math.sin(a))}A{n(q)} {n(q)} 0 {int(b - a > math.pi)} 1 {n(cx + q * math.cos(b))} {n(cy + q * math.sin(b))}'
    return out + f'<path d="{d}" fill="none" stroke="{light}" stroke-width="2" stroke-linecap="round"/>'


def crown(seed=3):
    """The full head of hair behind the face."""
    rnd, b = random.Random(seed), [(0, -84, 70), (-42, -70, 50), (42, -70, 50)]
    for i in range(19):
        a = math.radians(178 + i * 184 / 18)
        b.append((math.cos(a) * 86, -62 + math.sin(a) * (86 if i % 2 else 80), rnd.uniform(17, 23)))
    b += [(-85, -36, 16), (-86, -16, 14), (-84, 4, 12), (85, -36, 16), (86, -16, 14), (84, 4, 12)]
    b += [(x, y, 17) for x, y in ((-50, -98), (-22, -112), (8, -114), (36, -106), (60, -86), (-66, -74), (-34, -82), (-4, -88), (26, -84), (52, -62))]
    return b


FRINGE = [(-44, -72, 18), (-20, -76, 20), (6, -74, 20), (32, -76, 19), (54, -68, 16), (-72, -30, 13), (-66, -46, 16), (-50, -56, 17), (-31, -61, 16), (-12, -58, 17), (5, -53, 14), (22, -60, 17), (41, -58, 16), (57, -50, 16), (69, -36, 14), (75, -20, 9), (-76, -14, 9)]


def beard():
    """Short beard: solid along the jaw, breaking into single hairs on the cheeks."""
    rnd = random.Random(8)
    jaw = 'M-78 12C-78 44-77 58-71 80C-62 110-36 138-15 146Q0 150 15 146C36 138 62 110 71 80C77 58 78 44 78 12L71 22C70 46 66 62 57 78C49 92 42 100 32 109Q18 119 0 120Q-18 119-32 109C-42 100-49 92-57 78C-66 62-70 46-71 22z'
    hairs = []
    for s in (-1, 1):
        for i in range(17):                                  # the upper edge, hair by hair, growing down and in
            t = i / 16
            x, y = s * (71 - 34 * t ** 1.8), 20 + 84 * t ** .85
            l = rnd.uniform(8, 13)
            hairs.append(([(x - s * l * .5, y - l * .45), (x - s * l * .1, y + 1), (x + s * 2, y + l * .7)], 4.4, 'in'))
        for _ in range(9):                                   # a few strays on the cheek
            t = rnd.uniform(.1, .95)
            x, y = s * (60 - 26 * t ** 1.8 - rnd.uniform(0, 7)), 26 + 70 * t
            hairs.append(([(x, y), (x + s * 1.5, y + 6)], 1.7, 'both'))
    for i in range(9):
        x = -28 + i * 7
        hairs.append(([(x, 124), (x * .96, 115 + abs(x) * .06)], 3.6, 'out'))
    patch = shape('M-9 113Q0 109 9 113L6 122H-6z', INK)
    shine = ink(([(-40, 122), (-24, 134), (-10, 138)], 2, 'both'), ([(-58, 92), (-48, 110), (-38, 120)], 2, 'both'), ([(10, 138), (24, 134), (40, 122)], 2, 'both'), ([(58, 92), (48, 110), (38, 120)], 2, 'both'), fill='#8a8a8a')
    return shape(jaw, INK) + ink(*hairs) + patch + shine


def moustache():
    half = lambda s: shape(f'M{s * 3} 79Q{s * 16} 74 {s * 28} 81Q{s * 37} 84 {s * 43} 90Q{s * 34} 92 {s * 25} 89Q{s * 13} 85 {s * 3} 87z', INK) + ink(([(s * 38, 87), (s * 46, 96), (s * 47, 108)], 5, 'both'), ([(s * 8, 80), (s * 7, 75)], 2, 'both'), ([(s * 18, 78), (s * 20, 73)], 2, 'both'), ([(s * 29, 82), (s * 33, 78)], 2, 'both'))
    return half(-1) + half(1)


def eye(side, p):
    s = side
    X = lambda pts: [(s * (35 + x), 32 + y) for x, y in pts]
    white = f'M{n(s * 16)} 36Q{n(s * 25)} 26 {n(s * 38)} 26Q{n(s * 51)} 27 {n(s * 56)} 35Q{n(s * 45)} 41 {n(s * 33)} 42Q{n(s * 21)} 41 {n(s * 16)} 36z'
    x = s * 36 + 3                                          # looking a little to one side, like the photo
    iris = circ(x, 32, 10, INK, ry=11) + circ(x, 36, 6.2, '#6d6d6d', ry=4.4) + circ(x, 32, 4.4, INK) + circ(x - 3.6, 29.5, 3.5, PAPER) + circ(x + 4.4, 37, 1.6, PAPER)
    lid = ink((X([(-20, 5), (-10, -4), (4, -7), (16, -5), (24, 3)]), 7.4, 'both'), (X([(17, -4), (25, 2), (28, 2)]), 3.4, 'out'),
              (X([(-12, 9), (2, 11), (17, 7)]), 2.6, 'both'), (X([(-12, -10), (3, -13), (19, -9)]), 2, 'both'))
    shut = ink((X([(-20, 4), (-7, 10), (8, 10), (23, 3)]), 5.5, 'both'), (X([(12, 10), (18, 14)]), 2.5, 'out'))
    return shape(white) + g(iris, extra=p.clip(white)) + lid, shut


def brows(tilt=0):
    """Strong and nearly straight. tilt pulls the inner ends down."""
    out = ''
    for s in (-1, 1):
        out += shape(f'M{s * 12} {n(6 + tilt)}Q{s * 32} {n(1 + tilt * .4)} {s * 50}-3Q{s * 60}-2 {s * 68} 7Q{s * 62}-10 {s * 50}-15Q{s * 34} {n(-13 + tilt * .4)} {s * 13} {n(-5 + tilt)}z', INK)
        out += ink(([(s * 17, 5 + tilt), (s * 19, -9 + tilt)], 2.6, 'out'), ([(s * 27, 0), (s * 32, -15)], 2.4, 'out'), ([(s * 40, -4), (s * 47, -18)], 2.2, 'out'))
    return out


def eyes(p, tilt=0, dur=4.6, delay=0):
    (a, a2), (b, b2) = eye(-1, p), eye(1, p)
    o = p.loop(dur, [(0, 'opacity:1'), (.93, 'opacity:0'), (.97, 'opacity:1'), (1, 'opacity:1')], ease='step-end', delay=delay)
    s = p.loop(dur, [(0, 'opacity:0'), (.93, 'opacity:1'), (.97, 'opacity:0'), (1, 'opacity:0')], ease='step-end', delay=delay)
    return g(a + b, o) + g(a2 + b2, s) + brows(tilt)


CREASE = ink(([(-40, 66), (-49, 76), (-52, 86)], 2.4, 'both'), ([(40, 66), (49, 76), (52, 86)], 2.4, 'both'))
MOUTH = {
    'smirk': shape('M-31 88Q0 97 34 85Q27 106 2 109Q-21 107-31 88z', PAPER, 3.4) + ink(([(-37, 84), (-32, 88), (-29, 94)], 3, 'both'), ([(33, 82), (39, 85)], 3, 'both')) + CREASE,
    'grin': shape('M-37 86Q0 97 39 84Q34 118 2 120Q-29 118-37 86z', INK, 3.4) + shape('M-32 89Q0 99 34 87Q31 105 2 107Q-25 106-32 89z', PAPER) + CREASE,
    'flat': ink(([(-22, 97), (-2, 98), (24, 94)], 4.4, 'both')),
}


def neck():
    return (shape('M-46 88L-50 156Q0 184 50 156L46 88z', PAPER, 3) + shape('M-45 116Q0 176 45 116L46 134Q8 172-47 150z', 'url(#t3)') + ink(([(-20, 156), (-8, 172)], 2.4, 'both'), ([(20, 156), (8, 172)], 2.4, 'both')))


def body(mode):
    if mode == 'pm':
        jacket = 'M-46 138C-104 156-168 164-192 202L-214 360H214L192 202C168 164 104 156 46 138L0 200z'
        lapel = lambda s: shape(f'M{s * 50} 146L{s * 84} 178L{s * 116} 226L{s * 90} 236L{s * 100} 252L{s * 26} 360L{s * 20} 300z', PAPER, 3.5) + shape(f'M{s * 50} 146L{s * 84} 178L{s * 116} 226L{s * 90} 236L{s * 100} 252L{s * 26} 360L{s * 20} 300z', 'url(#t1)')
        return (neck() + shape(jacket, PAPER, 4) + shape(jacket, 'url(#t2)') + shape('M-50 146L0 200L50 146L30 360H-30z', PAPER) + lapel(-1) + lapel(1)
                + shape('M-13 204H13L20 226L30 360H-30L-20 226z', INK) + shape('M-13 204H13L18 224L0 232L-18 224z', INK, 2.5, PAPER) + ink(([(-14, 262), (12, 246)], 3, 'both'), ([(-18, 296), (17, 272)], 3, 'both'), fill='#777')
                + shape('M-48 134L0 198L48 134L64 168L28 230L0 200L-28 230L-64 168z', PAPER, 3.5)
                + ink(([(-162, 214), (-152, 280), (-158, 350)], 3, 'both'), ([(162, 214), (152, 280), (158, 350)], 3, 'both')))
    hood = 'M-50 132C-112 146-172 164-194 208L-214 360H214L194 208C172 164 112 146 50 132Q0 196-50 132z'
    return (neck() + shape(hood, INK, 4) + shape('M-58 124Q-100 138-80 170Q-46 208 0 212Q46 208 80 170Q100 138 58 124Q34 180 0 184Q-34 180-58 124z', INK, 4, PAPER)
            + ink(([(-28, 202), (-32, 240), (-28, 272)], 6, 'flat'), ([(28, 202), (34, 236), (31, 262)], 6, 'flat'), ([(-150, 214), (-142, 280), (-148, 350)], 3, 'both'), ([(150, 214), (142, 280), (148, 350)], 3, 'both'), fill=PAPER))


def headphones(cup=True):
    band = 'M-100 14C-116-186 116-186 100 14L86 12C98-152-98-152-86 12z'
    cups = ''.join(shape(f'M{s * 80}-6Q{s * 118}-18 {s * 122} 32Q{s * 120} 76 {s * 80} 64z', SPOT, 4.5) + shape(f'M{s * 76}-4H{s * 90}V62H{s * 76}z', INK) + ink(([(s * 106, 12), (s * 110, 30), (s * 106, 48)], 3.5, 'both')) for s in (-1, 1))
    return shape(band, SPOT, 4.5) + ink(([(-88, -66), (-54, -116), (0, -134)], 4, 'both'), fill=PAPER) + (cups if cup else '')


def head(p, mode='pm', mouth='smirk', tilt=0, sway=True, delay=0):
    ears = ''.join(shape(f'M{s * 72} 10Q{s * 96}-2 {s * 95} 28Q{s * 93} 60 {s * 72} 60z', PAPER, 3) + ink(([(s * 78, 18), (s * 88, 18), (s * 86, 36), (s * 79, 46)], 2.4, 'both')) for s in (-1, 1))
    skin = (shape(FACE, PAPER, 4) + shape('M-76-30V-12Q-60-30-40-38Q0-46 40-38Q62-30 76-10V-30z', 'url(#t1)')
            + shape('M74 30C70 58 60 74 52 84Q60 60 58 34Q66 24 76 0z', 'url(#t1)'))
    nose = ink(([(9, 34), (13, 54), (17, 63)], 3, 'both'), ([(-13, 64), (-8, 70), (-3, 69)], 3, 'both'), ([(-3, 69), (4, 73), (10, 69)], 3.2, 'both'), ([(17, 63), (17, 70), (10, 70)], 3.2, 'both'))
    parts = curls(crown()) + ears + skin + beard() + nose + MOUTH[mouth] + moustache() + eyes(p, tilt, delay=delay)
    wob = p.loop(3.4, [(0, 'transform:rotate(-.5deg)'), (.5, 'transform:rotate(.7deg)'), (1, 'transform:rotate(-.5deg)')], (0, -60), delay=delay) if sway else ''
    parts += g(curls(FRINGE, seed=6), wob)
    return parts + (headphones() if mode == 'dev' else '')


def bust(p, mode='pm', mouth='smirk', tilt=0, delay=0):
    nod = p.loop(5.2, [(0, 'transform:translateY(0) rotate(0deg)'), (.5, 'transform:translateY(3px) rotate(.8deg)'), (1, 'transform:translateY(0) rotate(0deg)')], (0, 130), delay=delay)
    return body(mode) + g(head(p, mode, mouth, tilt, delay=delay), nod)


# the dip pen, nib at the origin
PEN = (shape('M0 0L9-34Q14-46 24-50L36-38Q34-26 22-20z', PAPER, 3) + ink(([(2, -3), (16, -24), (20, -31)], 2.2, 'flat')) + circ(20, -31, 3.2, INK)
       + shape('M22-52L38-36L128-138Q136-152 128-160Q118-168 106-158z', SPOT, 4) + shape('M22-52L38-36L48-47L32-63z', INK) + ink(([(52, -76), (112, -146)], 4, 'both'), fill=PAPER))
