"""Last panel: a rooftop at the end of the day. To be continued."""
from hero import *

T = 12


def city(x0, x1, floor, seed, hi, fill, lit=False):
    rnd, d, win, x = random.Random(seed), '', '', x0
    while x < x1:
        w, h = rnd.randint(38, 86), rnd.randint(int(hi * .45), hi)
        d += f'M{x} {floor}V{floor - h}H{x + w}V{floor}z'
        if rnd.random() < .5:
            d += f'M{x + w * .3:.0f} {floor - h}v-14h16v14z'
        if lit:
            for a in range(x + 9, x + w - 12, 15):
                for b in range(floor - h + 14, floor - 14, 24):
                    if rnd.random() < .32:
                        win += f'M{a} {b}h7v11h-7z'
        x += w + rnd.randint(-4, 6)
    return shape(d, fill) + (shape(win, SPOT) if win else '')


def minaret(x, floor, h):
    d = (f'M{x - 11} {floor}V{floor - h * .5}H{x + 11}V{floor}zM{x - 17} {floor - h * .5}h34l-5-9h-24zM{x - 8} {floor - h * .5 - 9}v{-h * .22}h16v{h * .22}z'
         f'M{x - 13} {floor - h * .72 - 9}h26l-4-7h-18zM{x - 6} {floor - h * .72 - 16}q-5-16 6-32q11 16 6 32z')
    return shape(d, INK) + ink(([(x, floor - h * .72 - 44), (x, floor - h * .72 - 64)], 3, 'flat')) + shape(f'M{x + 5} {floor - h * .72 - 76}a7 7 0 1 0 2 11a6 6 0 1 1-2-11z', INK)


def dome(x, floor, r):
    return shape(f'M{x - r} {floor}V{floor - r * .7}Q{x - r * 1.05} {floor - r * 1.9} {x} {floor - r * 2.1}Q{x + r * 1.05} {floor - r * 1.9} {x + r} {floor - r * .7}V{floor}z', INK) + ink(([(x, floor - r * 2), (x, floor - r * 2.5)], 3, 'flat'))


def sitter(p, x, y, k):
    """Seen from behind, looking at the city."""
    wave = p.loop(1.7, [(0, 'transform:rotate(-4deg) scaleY(1)'), (.5, 'transform:rotate(7deg) scaleY(1.12)'), (1, 'transform:rotate(-4deg) scaleY(1)')], (30, 128))
    tail = p.loop(2.3, [(0, 'transform:rotate(3deg)'), (.5, 'transform:rotate(-9deg) scaleY(1.1)'), (1, 'transform:rotate(3deg)')], (30, 134))
    hair = p.loop(2.9, [(0, 'transform:skewX(0deg)'), (.5, 'transform:skewX(-4deg)'), (1, 'transform:skewX(0deg)')], (0, 60))
    scarf = (g(shape('M20 118Q100 92 160 126T292 104Q300 122 288 134Q220 160 150 150T24 146z', SPOT, 5), wave)
             + g(shape('M20 126Q90 130 140 168T248 178Q250 196 236 202Q170 206 116 184T18 150z', SPOT, 5), tail))
    back = 'M-50 122C-118 136-172 158-190 206Q-206 290-196 372H196Q206 290 190 206C172 158 118 136 50 122z'
    arms = ink(([(-176, 220), (-150, 300), (-158, 372)], 4, 'both'), ([(176, 220), (150, 300), (158, 372)], 4, 'both'), ([(-60, 212), (0, 236), (60, 212)], 4, 'both'), ([(0, 240), (4, 300), (-2, 366)], 3, 'both'))
    skull = shape('M-80-20C-86 40-70 92-46 118Q0 136 46 118C70 92 86 40 80-20C70-100-70-100-80-20z', INK) + shape(spikes([(-60, 84), (-52, 142), (-34, 104), (-14, 150), (2, 106), (22, 148), (36, 102), (54, 138), (62, 80), (0, 40)], .12), INK)
    lines = (ink(*[([(4, -58), (x * .55, -20 + abs(x) * .1), (x, y)], 2.6, 'in') for x, y in ((-66, 40), (-44, 84), (-20, 100), (6, 92), (28, 102), (48, 80), (68, 36))], fill='#6b6b6b')
             + ink(([(-84, -66), (-56, -84), (-28, -90)], 8, 'both'), ([(40, -90), (72, -76), (92, -58)], 8, 'both'), ([(-62, -8), (-50, -26), (-36, -36)], 5, 'both'), ([(34, -36), (48, -26), (58, -8)], 5, 'both'), fill=PAPER))
    cups = ''.join(shape(f'M{s * 74}-6Q{s * 110}-14 {s * 112} 32Q{s * 110} 74 {s * 74} 64z', SPOT, 5) for s in (-1, 1))
    band = shape('M-94 6C-112-172 112-172 94 6L80 4C94-138-94-138-80 4z', SPOT, 5)
    return g(shape(back, PAPER, 6) + shape(back, 'url(#t2)') + arms + scarf + g(shape(spikes(CROWN, .13), INK, 5, PAPER) + shape(spikes(CROWN, .13), INK), hair) + skull + lines + band + cups
             + shape('M-60 116Q0 150 60 116L66 146Q0 184-66 146z', SPOT, 5) + ink(([(-40, 140), (0, 158), (44, 138)], 3, 'both')), at=f'translate({x} {y}) scale({k})')


def scene(p, W, H, sun, man, words):
    pts = [(14, 14), (W - 14, 14), (W - 14, H - 14), (14, H - 14)]
    fl = H - 78
    sx, sy, r = sun
    rays = g(shape(''.join(poly([(sx, sy), (sx + math.cos(a) * 1400, sy + math.sin(a) * 1400), (sx + math.cos(a + .13) * 1400, sy + math.sin(a + .13) * 1400)]) for a in [i * math.tau / 24 for i in range(24)]), 'url(#t1)'),
             p.loop(40, [(0, 'transform:rotate(0deg)'), (1, 'transform:rotate(60deg)')], (sx, sy), 'linear'))
    pyr = shape(f'M{sx - 330} {fl}l118-150l118 150zM{sx - 190} {fl}l76-98l76 98z', MID, 4) + shape(f'M{sx - 212} {fl - 150}l118 150h-84zM{sx - 114} {fl - 98}l76 98h-52z', 'url(#t3)')
    drift = lambda d, a, b: p.loop(d, [(0, f'transform:translateX({a}px)'), (1, f'transform:translateX({b}px)')], ease='linear', rest=f'transform:translateX({(a + b) // 2}px)')
    puff = lambda x, y, k: g(shape('M-90 0Q-96-26-64-28Q-54-58-18-48Q6-74 36-48Q72-54 74-26Q104-24 96 0z', PAPER, 4 / k) + ink(([(-50, -12), (-20, -18), (10, -10)], 3, 'both')), at=f'translate({x} {y}) scale({k})')
    clouds = g(puff(0, H * .2, .9), drift(46, -140, W + 140)) + g(puff(0, H * .36, .6), drift(62, W + 100, -120))
    birds = ''
    for i, (bx, by, bk) in enumerate([(0, 0, 1), (46, 24, .8), (-40, 30, .7)]):
        a, b = ink(([(-20, -10), (-8, -4), (0, 4)], 5, 'both'), ([(0, 4), (8, -4), (20, -10)], 5, 'both')), ink(([(-20, 8), (-9, 0), (0, 2)], 5, 'both'), ([(0, 2), (9, 0), (20, 8)], 5, 'both'))
        birds += g(p.boil([a, b], .5 + i * .06), at=f'translate({bx} {by}) scale({bk})')
    birds = g(g(birds, at=f'translate(0 {H * .3:.0f})'), drift(17, W + 60, -100))
    ledge = rect(0, H - 60, W, 60, PAPER, 5) + rect(0, H - 60, W, 60, 'url(#t1)') + rect(0, H - 60, W, 13, PAPER, 4) + ink(([(W * .1, H - 34), (W * .16, H - 30), (W * .2, H - 36)], 3, 'both'), ([(W * .62, H - 28), (W * .7, H - 32)], 3, 'both'))
    bg = shape(poly(pts), PAPER) + rays + circ(sx, sy, r, SPOT, 5) + clouds + birds + pyr
    far = city(0, W, fl + 20, 3, 74, '#8d8d8d') + minaret(int(sx + 118), fl + 18, 210) + dome(int(sx + 178), fl + 18, 36) + minaret(int(sx + 240), fl + 18, 168) + city(0, W, fl + 20, 12, 58, INK, True)
    p.add(rect(1, 1, W - 2, H - 2, PAPER, 0, 10), p.panel(pts, bg + far + ledge + sitter(p, *man) + words))


def continued(p, x, y, size):
    s = 'transform:translateX({}px)'.format
    nudge = p.loop(1.4, [(0, s(0)), (.5, s(-12)), (1, s(0))])
    w = width('TO BE CONTINUED', size, 'hit', 1)
    d = shape(poly([(x - 34, y - size * .62), (x + 8, y - size * 1.3), (x + 8, y - size * 1.08), (x + w + 40, y - size * 1.08), (x + w + 28, y + size * .3), (x + 8, y + size * .3), (x + 8, y + size * .1 + 4)]), INK, 5, PAPER)
    return g(d + text('TO BE CONTINUED', x + 14, y - size * .06, size, 'hit', 'start', SPOT, .12, 1), nudge)


DESC = ('Last manga panel. The hero sits on a rooftop, seen from behind, scarf in the wind, looking over a city of minarets and pyramids at sunset. To be continued.')

if __name__ == '__main__':
    p = Page(1000, 440, DESC, T)
    ar = lambda x, y, z: g(text(arabic('يتبع'), x, y, z, 'ar', fill=PAPER, edge=18, edgec=INK), p.loop(3, [(0, 'transform:rotate(-3deg)'), (.5, 'transform:rotate(3deg)'), (1, 'transform:rotate(-3deg)')], (x, y - 20)))
    scene(p, 1000, 440, (430, 200, 118), (770, 176, .74), continued(p, 60, 412, 46) + ar(150, 118, 96))
    p.save('../end.svg')
    p = Page(620, 640, DESC, T)
    scene(p, 620, 640, (330, 300, 120), (420, 372, .74), continued(p, 62, 612, 46) + ar(140, 128, 96))
    p.save('../end-small.svg')
