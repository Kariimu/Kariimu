"""The hero: one original character, two modes. 'pm' wears glasses and a collar, 'dev' wears headphones and a hoodie."""
from ink import *

FACE = 'M-78-24C-80 14-79 46-73 74C-64 104-34 133-13 141Q0 144 13 141C34 133 64 104 73 74C79 46 80 14 78-24C76-96-76-96-78-24z'
CROWN = [(-86, 46), (-104, 62), (-97, 18), (-126, 22), (-104, -26), (-140, -46), (-102, -66), (-118, -112), (-74, -104),
         (-66, -152), (-30, -124), (4, -172), (26, -126), (72, -154), (74, -106), (122, -116), (102, -62), (140, -44),
         (106, -22), (124, 20), (97, 20), (102, 64), (86, 46), (70, -20), (-70, -20)]
BANGS = [(-90, 34), (-84, -6), (-74, 22), (-58, -28), (-60, 12), (-30, -34), (-34, 20), (-2, -40), (12, 30), (24, -36),
         (40, 14), (50, -34), (64, 16), (74, -14), (90, 34), (100, -40), (60, -108), (-56, -110), (-100, -44)]


def eye(side, p=None, mood='sure'):
    s = side
    X = lambda pts: [(s * (36 + x), 34 + y) for x, y in pts]
    white = f'M{n(s * 16)} 38Q{n(s * 26)} 23 {n(s * 42)} 25Q{n(s * 56)} 28 {n(s * 59)} 38Q{n(s * 46)} 50 {n(s * 30)} 49Q{n(s * 20)} 47 {n(s * 16)} 38z'
    look = -3
    iris = (circ(s * 37 + look, 36, 11.5, INK, ry=14) + circ(s * 37 + look, 41, 7.5, '#8a8a8a', ry=6) + circ(s * 37 + look, 36, 4.5, INK, ry=6)
            + circ(s * 37 + look - 4, 29.5, 4.2, PAPER, ry=4.6) + circ(s * 37 + look + 5, 43, 2, PAPER))
    c = p.clip(white) if p else ''
    lid = ink((X([(-22, 6), (-12, -7), (6, -11), (20, -4), (26, 5)]), 7.5, 'both'), (X([(18, -5), (27, 1), (31, -1)]), 4, 'out'),
              (X([(-10, 14), (4, 17), (18, 11)]), 2.4, 'both'), (X([(-14, -14), (4, -19), (20, -13)]), 1.8, 'both'))
    open_ = shape(white) + g(iris, extra=c) + lid
    shut = ink((X([(-22, 6), (-8, 11), (8, 11), (26, 4)]), 5.5, 'both'), (X([(12, 11), (18, 15)]), 2.5, 'out'))
    return open_, shut


def brows(tilt=5):
    L = [(-62, -2 - tilt), (-44, -10), (-18, 6 + tilt / 2)]
    return ink((L, 9, 'in'), ([(-x, y) for x, y in L], 9, 'in'))


def eyes(p, tilt=5, dur=4.6, delay=0):
    (a, a2), (b, b2) = eye(-1, p), eye(1, p)
    o = p.loop(dur, [(0, 'opacity:1'), (.93, 'opacity:0'), (.97, 'opacity:1'), (1, 'opacity:1')], ease='step-end', delay=delay)
    s = p.loop(dur, [(0, 'opacity:0'), (.93, 'opacity:1'), (.97, 'opacity:0'), (1, 'opacity:0')], ease='step-end', delay=delay)
    return g(g(a + b, o) + g(a2 + b2, s), at='translate(0 8) scale(1 .78)') + g(brows(tilt), at='translate(0 5)')


MOUTH = {
    'smirk': g(ink(([(-24, 90), (-6, 95), (14, 92), (30, 82)], 4.5, 'both'), ([(28, 78), (33, 82), (33, 87)], 2.4, 'both'), ([(-6, 105), (6, 105)], 2.2, 'both')), at='translate(0 9)'),
    'grin': g(shape('M-32 80Q0 90 34 76Q30 108 2 111Q-24 110-32 80z', PAPER, 3.4) + ink(([(-30, 88), (0, 97), (31, 86)], 2, 'both'), ([(-37, 78), (-32, 81), (-31, 86)], 2.6, 'both'), ([(33, 72), (36, 77), (35, 82)], 2.6, 'both')), at='translate(0 9)'),
    'flat': g(ink(([(-20, 92), (0, 90), (20, 92)], 4, 'both'), ([(-6, 104), (6, 104)], 2, 'both')), at='translate(0 9)'),
}


def neck():
    return (shape('M-42 84L-46 154Q0 180 46 154L42 84z', PAPER, 3) + shape('M-41 112Q0 164 41 112L42 130Q8 166-43 146z', 'url(#t3)') + ink(([(-20, 152), (-8, 168)], 2.4, 'both'), ([(20, 152), (8, 168)], 2.4, 'both')))


def body(mode):
    if mode == 'pm':
        jacket = 'M-46 138C-104 156-168 164-192 202L-214 360H214L192 202C168 164 104 156 46 138L0 200z'
        return (neck() + shape(jacket, INK, 4) + shape('M-44 134L0 196L44 134L60 164L25 224L0 200L-25 224L-60 164z', PAPER, 3.5)
                + shape('M-12 199H12L17 218L0 226L-17 218z', SPOT, 3) + shape('M-13 222L0 227L13 222L24 360H-24z', SPOT, 3)
                + ink(([(-66, 166), (-54, 240), (-26, 340)], 3, 'both'), ([(66, 166), (54, 240), (26, 340)], 3, 'both'), ([(-160, 220), (-150, 280), (-156, 350)], 3, 'both'), ([(160, 220), (150, 280), (156, 350)], 3, 'both'), fill=PAPER))
    hood = 'M-50 132C-112 146-172 164-194 208L-214 360H214L194 208C172 164 112 146 50 132Q0 196-50 132z'
    return (neck() + shape(hood, PAPER, 4) + shape(hood, 'url(#t2)') + shape('M-58 124Q-100 138-80 170Q-46 208 0 212Q46 208 80 170Q100 138 58 124Q34 180 0 184Q-34 180-58 124z', PAPER, 4)
            + ink(([(-28, 202), (-32, 240), (-28, 272)], 5, 'flat'), ([(28, 202), (34, 236), (31, 262)], 5, 'flat'), ([(-150, 214), (-142, 280), (-148, 350)], 3, 'both'), ([(150, 214), (142, 280), (148, 350)], 3, 'both')))


def head(p, mode='pm', mouth='smirk', tilt=5, sway=True, delay=0):
    ears = ''.join(shape(f'M{s * 76} 14Q{s * 98} 4 {s * 95} 32Q{s * 92} 58 {s * 74} 56z', PAPER, 3) + ink(([(s * 82, 22), (s * 90, 24), (s * 84, 42)], 2.2, 'both')) for s in (-1, 1))
    crown = shape(spikes(CROWN, .13), INK)
    shine = ink(([(-92, -58), (-60, -74), (-30, -78)], 9, 'both'), ([(-20, -80), (4, -82)], 7, 'both'), ([(48, -76), (74, -68), (94, -54)], 8, 'both'),
                ([(-78, -88), (-52, -100), (-40, -102)], 4, 'both'), ([(20, -104), (44, -100)], 4, 'both'), fill=PAPER)
    bangs = shape(spikes(BANGS, .1), INK)
    locks = ink(([(-34, 14), (-22, -30), (-4, -66)], 2, 'in'), ([(12, 24), (10, -24), (-2, -66)], 2, 'in'), ([(40, 8), (32, -34), (14, -64)], 2, 'in'), ([(-60, 6), (-52, -34), (-30, -66)], 2, 'in'), ([(64, 10), (56, -30), (34, -62)], 2, 'in'), fill='#777')
    skin = (shape(FACE, PAPER, 4) + shape('M-78-24V26Q-60 12-50 22Q-36 8-24 26Q-10 4 14 36Q26 4 42 22Q60 8 78 26V-24z', 'url(#t1)')
            + shape('M73 74C64 104 34 133 13 141Q0 144-6 142Q40 122 56 76Q64 46 78 20Q80 48 73 74z', 'url(#t1)'))
    nose = ink(([(6, 44), (-4, 66), (3, 70)], 2.8, 'both')) + shape('M3 70L10 66L6 72z', INK) + ink(([(-58, 84), (-50, 98), (-38, 108)], 1.8, 'both'))
    blush = ink(([(-62, 62), (-56, 56)], 1.8, 'both'), ([(-54, 64), (-48, 58)], 1.8, 'both'), ([(-46, 66), (-40, 60)], 1.8, 'both'))
    parts = crown + ears + skin + nose + blush + MOUTH[mouth] + eyes(p, tilt, delay=delay)
    wob = p.loop(3.2, [(0, 'transform:rotate(-1.2deg)'), (.5, 'transform:rotate(1.4deg)'), (1, 'transform:rotate(-1.2deg)')], (0, -90), delay=delay) if sway else ''
    parts += g(bangs + locks + shine, wob)
    if mode == 'pm':
        lens = 'M-66 18H-14Q-10 18-11 26L-16 48Q-18 56-28 56H-50Q-60 56-63 46L-69 26Q-70 18-66 18z'
        lens2 = 'M66 18H14Q10 18 11 26L16 48Q18 56 28 56H50Q60 56 63 46L69 26Q70 18 66 18z'
        glint = g(shape('M-90 70L-60 0H-44L-74 70zM-66 70L-36 0H-30L-60 70z', PAPER), p.loop(4.6, [(0, 'transform:translateX(-60px)'), (.6, 'transform:translateX(-60px)'), (.78, 'transform:translateX(200px)'), (1, 'transform:translateX(200px)')], ease='linear', delay=delay))
        parts += g(glint, extra=p.clip(lens + lens2) + ' opacity=".9"') + shape(lens + lens2, 'none', 5) + ink(([(-12, 28), (0, 23), (12, 28)], 5, 'flat'), ([(-68, 26), (-80, 22)], 4.5, 'flat'), ([(68, 26), (80, 22)], 4.5, 'flat'))
    else:
        band = 'M-98 14C-112-168 112-168 98 14L84 12C96-134-96-134-84 12z'
        cups = ''.join(shape(f'M{s * 78}-4Q{s * 116}-16 {s * 120} 34Q{s * 118} 78 {s * 78} 66z', SPOT, 4.5) + shape(f'M{s * 74}-2H{s * 88}V64H{s * 74}z', INK) + ink(([(s * 104, 14), (s * 108, 32), (s * 104, 50)], 3.5, 'both')) for s in (-1, 1))
        parts += shape(band, SPOT, 4.5) + ink(([(-84, -60), (-50, -106), (0, -122)], 4, 'both'), fill=PAPER) + cups
    return parts


def bust(p, mode='pm', mouth='smirk', tilt=5, delay=0):
    nod = p.loop(5.2, [(0, 'transform:translateY(0) rotate(0deg)'), (.5, 'transform:translateY(3px) rotate(.8deg)'), (1, 'transform:translateY(0) rotate(0deg)')], (0, 130), delay=delay)
    return body(mode) + g(head(p, mode, mouth, tilt, delay=delay), nod)


# the dip pen, nib at the origin
PEN = (shape('M0 0L9-34Q14-46 24-50L36-38Q34-26 22-20z', PAPER, 3) + ink(([(2, -3), (16, -24), (20, -31)], 2.2, 'flat')) + circ(20, -31, 3.2, INK)
       + shape('M22-52L38-36L128-138Q136-152 128-160Q118-168 106-158z', SPOT, 4) + shape('M22-52L38-36L48-47L32-63z', INK) + ink(([(52, -76), (112, -146)], 4, 'both'), fill=PAPER))
