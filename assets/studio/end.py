"""The last scene: the day ends on a rooftop, the city goes dark, and then somebody needs a store."""
from cover import caption, sfx
from hero import *

T = 28
NIGHT, END, CALL, LOOK, LEAP, NEXT = 4.6, 6.8, 9.6, 14, 18.4, 20.4


def blocks(x0, x1, floor, seed, hi):
    rnd, x = random.Random(seed), x0
    while x < x1:
        w, h = rnd.randint(38, 86), rnd.randint(int(hi * .45), hi)
        yield x, w, h, rnd.random() < .5
        x += w + rnd.randint(-4, 6)


def city(x0, x1, floor, seed, hi, fill, lit=False):
    d = ''.join(f'M{x} {floor}V{floor - h}H{x + w}V{floor}z' + (f'M{x + w * .3:.0f} {floor - h}v-14h16v14z' if tank else '') for x, w, h, tank in blocks(x0, x1, floor, seed, hi))
    return shape(d, fill) + (''.join(windows(x0, x1, floor, seed, hi, 1)) if lit else '')


def windows(x0, x1, floor, seed, hi, parts, base=16):
    """Every lit window sits inside a building. In parts, so they can come on a few at a time."""
    rnd, out = random.Random(seed + 1), [''] * parts
    for x, w, h, _ in blocks(x0, x1, floor, seed, hi):
        for a in range(x + 9, x + w - 12, 15):
            for b in range(floor - h + 9, floor - base - 10, 18):
                if rnd.random() < .5:
                    out[rnd.randrange(parts)] += f'M{a} {b}h7v10h-7z'
    return [shape(d, SPOT) for d in out]


def minaret(x, floor, h):
    d = (f'M{x - 11} {floor}V{floor - h * .5}H{x + 11}V{floor}zM{x - 17} {floor - h * .5}h34l-5-9h-24zM{x - 8} {floor - h * .5 - 9}v{-h * .22}h16v{h * .22}z'
         f'M{x - 13} {floor - h * .72 - 9}h26l-4-7h-18zM{x - 6} {floor - h * .72 - 16}q-5-16 6-32q11 16 6 32z')
    return shape(d, INK) + ink(([(x, floor - h * .72 - 44), (x, floor - h * .72 - 64)], 3, 'flat')) + shape(f'M{x + 5} {floor - h * .72 - 76}a7 7 0 1 0 2 11a6 6 0 1 1-2-11z', INK)


def dome(x, floor, r):
    return shape(f'M{x - r} {floor}V{floor - r * .7}Q{x - r * 1.05} {floor - r * 1.9} {x} {floor - r * 2.1}Q{x + r * 1.05} {floor - r * 1.9} {x + r} {floor - r * .7}V{floor}z', INK) + ink(([(x, floor - r * 2), (x, floor - r * 2.5)], 3, 'flat'))


def back_of_head():
    """All curls. The ones facing the sun catch its colour."""
    rnd = random.Random(31)
    rim = [(-60, 100), (-82, 62), (-95, 14), (-101, -38), (-92, -90), (-60, -130), (0, -148), (60, -130), (92, -90), (101, -38), (95, 14), (82, 62), (60, 100), (30, 112), (0, 108), (-30, 112)]
    line = curve(rim, 4, True)
    clumps, edge, tips, gold = '', '', [], []
    for i, (x, y) in enumerate(line[::2]):
        r = rnd.uniform(8, 12)
        clumps += circ(x, y, r, INK)
        edge += circ(x, y, r + 4.5, PAPER)
        l = math.hypot(x, y + 20)
        c = coil(x + x / l * r * .8, y + (y + 20) / l * r * .8, rnd.uniform(6, 9), rnd.uniform(0, 6.3), 1.05, 3.4)
        tips.append(c)
    halo = f'<path d="{poly(line)}" fill="{PAPER}" stroke="{PAPER}" stroke-width="12"/>' + edge + shape(''.join(stroke(*c) for c in tips), PAPER, 9, PAPER)
    dim, lit = [], []
    big = scatter(rim, 23, 4, (-105, -150, 105, 115))
    small = [q for q in scatter(rim, 11, 7, (-105, -150, 105, 115)) if all((q[0] - a) ** 2 + (q[1] - b) ** 2 > 230 for a, b in big)]
    for pts, lo, hi, w in ((big, 8.5, 12.5, 3.3), (small, 3.5, 6, 2.1)):
        for x, y in pts:
            sun = -x / 100 + rnd.uniform(-.2, .2)
            c = coil(x, y, rnd.uniform(lo, hi), math.atan2(y + 20, x) + rnd.uniform(-.8, .8), rnd.uniform(.9, 1.5) if hi > 10 else rnd.uniform(.5, .85), w)
            (gold if sun > .5 else lit if sun > .05 else dim).append(c)
    return halo + clumps + shape(poly(line), INK) + ink(*tips) + ink(*dim, fill='#5c5c5c') + ink(*lit, fill='#d9d9d9') + ink(*gold, fill=SPOT)


def sitter(p, x, y, k):
    """Seen from behind, looking at the city."""
    wave = p.loop(1.7, [(0, 'transform:rotate(-4deg) scaleY(1)'), (.5, 'transform:rotate(7deg) scaleY(1.12)'), (1, 'transform:rotate(-4deg) scaleY(1)')], (30, 138))
    tail = p.loop(2.3, [(0, 'transform:rotate(3deg)'), (.5, 'transform:rotate(-9deg) scaleY(1.1)'), (1, 'transform:rotate(3deg)')], (30, 144))
    breath = p.loop(4.4, [(0, 'transform:translateY(0)'), (.5, 'transform:translateY(-4px)'), (1, 'transform:translateY(0)')])
    nod = p.loop(4.4, [(0, 'transform:rotate(-1.5deg)'), (.5, 'transform:rotate(2deg)'), (1, 'transform:rotate(-1.5deg)')], (0, 120))
    scarf = (g(shape('M20 126Q100 96 160 132T292 110Q302 124 290 142Q220 170 150 158T24 156z', SPOT, 5) + ink(([(50, 134), (120, 124), (180, 144)], 3.4, 'both'), ([(200, 146), (250, 138), (284, 126)], 3.4, 'both')), wave)
             + g(shape('M20 136Q90 138 140 176T248 186Q252 204 236 212Q170 214 116 192T18 160z', SPOT, 5) + ink(([(60, 154), (120, 176), (170, 192)], 3.4, 'both')), tail))
    back = 'M-54 126C-120 142-176 160-198 212Q-220 300-216 384H216Q220 300 198 212C176 160 120 142 54 126z'
    seams = ink(([(-182, 226), (-160, 300), (-168, 384)], 4.5, 'both'), ([(182, 226), (160, 300), (168, 384)], 4.5, 'both'), ([(-128, 330), (-104, 344), (-84, 340)], 4, 'both'), ([(118, 318), (98, 336), (76, 334)], 4, 'both'), ([(0, 268), (5, 320), (-2, 380)], 3.4, 'both'), fill=PAPER)
    glow = ink(([(-60, 134), (-130, 154), (-186, 196), (-206, 270)], 8, 'both'), fill=SPOT)
    hood = shape('M-84 146Q-104 226-52 254Q0 276 52 254Q104 226 84 146Q0 196-84 146z', INK, 5, PAPER) + ink(([(-66, 186), (-52, 226), (-14, 246)], 4, 'both'), ([(66, 186), (52, 226), (14, 246)], 4, 'both'), ([(-34, 200), (0, 216), (34, 200)], 4, 'both'), fill=PAPER)
    neck = shape('M-46 76L-52 156H52L46 76z', PAPER, 5) + shape('M-46 76L-49 128H49L46 76z', 'url(#t3)')
    cups = ''.join(shape(f'M{s * 84}-22H{s * 100}V60H{s * 84}z', INK, 4) + shape(f'M{s * 98}-26Q{s * 124}-24 {s * 125} 18Q{s * 124} 62 {s * 98} 64z', SPOT, 5) + ink(([(s * 112, -8), (s * 116, 18), (s * 112, 44)], 4, 'both')) for s in (-1, 1))
    band = shape('M-112-20C-122-172 122-172 112-20L96-22C100-142-100-142-96-22z', SPOT, 5) + ink(([(-98, -66), (-66, -112), (-10, -129)], 5, 'both'), fill=PAPER)
    return g(g(shape(back, INK, 11, PAPER) + shape(back, INK) + seams + glow, breath) + g(neck + share(p, 'back', back_of_head) + cups + band, nod) + g(hood, breath) + scarf
             + shape('M-64 120Q0 158 64 120L72 154Q0 194-72 154z', SPOT, 5) + ink(([(-46, 146), (0, 166), (48, 146)], 3.6, 'both'), ([(-30, 158), (0, 176), (34, 158)], 3, 'both')), at=f'translate({x} {y}) scale({k})')


def shop(c=INK, light=PAPER):
    """The sign in the sky: a little shop with a striped awning."""
    out = rect(-46, -14, 92, 62, c) + rect(-34, 4, 34, 26, light) + rect(10, 4, 24, 44, light) + shape('M-46-46H46L60-12H-60z', c)
    return out + shape('M-28-46H-10L-14-12H-36zM10-46H28L36-12H14z', light) + ''.join(circ(-48 + i * 24, -12, 12, light if i % 2 else c) for i in range(5))


def rooftop(p, W, H, sun, man, sign, words):
    """Sunset, nightfall, and a call for help."""
    fl = H - 78
    sx, sy, r = sun
    day = p.track([(0, 'opacity:1'), (NIGHT, 'opacity:1'), (NIGHT + 1.6, 'opacity:0'), (T, 'opacity:0')])
    dark = lambda o: p.track([(0, 'opacity:0'), (NIGHT - .6, 'opacity:0'), (NIGHT + 1.6, f'opacity:{o}'), (T, f'opacity:{o}')])
    drop = fl + 24 - (sy - r)
    sink = p.track([(0, 'transform:translateY(0px)'), (NIGHT + 1.4, f'transform:translateY({drop}px)'), (T, f'transform:translateY({drop}px)')], 'ease-in')
    rays = g(g(shape(''.join(poly([(sx, sy), (sx + math.cos(a) * 1400, sy + math.sin(a) * 1400), (sx + math.cos(a + .13) * 1400, sy + math.sin(a + .13) * 1400)]) for a in [i * math.tau / 24 for i in range(24)]), 'url(#t1)'),
               p.loop(40, [(0, 'transform:rotate(0deg)'), (1, 'transform:rotate(60deg)')], (sx, sy), 'linear')), day)
    pyr = shape(f'M{sx - 330} {fl}l118-150l118 150zM{sx - 190} {fl}l76-98l76 98z', MID, 4) + shape(f'M{sx - 212} {fl - 150}l118 150h-84zM{sx - 114} {fl - 98}l76 98h-52z', 'url(#t3)')
    drift = lambda d, a, b: p.loop(d, [(0, f'transform:translateX({a}px)'), (1, f'transform:translateX({b}px)')], ease='linear', rest=f'transform:translateX({(a + b) // 2}px)')
    puff = lambda x, y, k: g(shape('M-90 0Q-96-26-64-28Q-54-58-18-48Q6-74 36-48Q72-54 74-26Q104-24 96 0z', PAPER, 4 / k) + ink(([(-50, -12), (-20, -18), (10, -10)], 3, 'both')), at=f'translate({x} {y}) scale({k})')
    clouds = g(puff(0, H * .2, .9), drift(46, W * .1, W + 140)) + g(puff(0, H * .36, .6), drift(62, W * .8, -120))
    birds = ''
    for i, (bx, by, bk) in enumerate([(0, 0, 1), (46, 24, .8), (-40, 30, .7)]):
        a, b = ink(([(-20, -10), (-8, -4), (0, 4)], 5, 'both'), ([(0, 4), (8, -4), (20, -10)], 5, 'both')), ink(([(-20, 8), (-9, 0), (0, 2)], 5, 'both'), ([(0, 2), (9, 0), (20, 8)], 5, 'both'))
        birds += g(p.boil([a, b], .5 + i * .06), at=f'translate({bx} {by}) scale({bk})')
    birds = g(g(birds, at=f'translate(0 {H * .3:.0f})'), drift(17, W * .7, -300))
    rnd = random.Random(8)
    stars = ''.join(g(''.join(circ(rnd.uniform(24, W - 24), rnd.uniform(24, fl * .62), rnd.uniform(1.4, 3.2), PAPER) for _ in range(20)), p.loop(3.4, [(0, 'opacity:1'), (.5, 'opacity:.35'), (1, 'opacity:1')], delay=-1.7 * i)) for i in range(2))
    ledge = rect(0, H - 60, W, 60, PAPER, 5) + rect(0, H - 60, W, 60, 'url(#t1)') + rect(0, H - 60, W, 13, PAPER, 4) + ink(([(W * .1, H - 34), (W * .16, H - 30), (W * .2, H - 36)], 3, 'both'), ([(W * .62, H - 28), (W * .7, H - 32)], 3, 'both'))
    sky = rect(0, 0, W, H, PAPER) + rays + g(circ(sx, sy, r, SPOT, 5), sink) + g(clouds + birds, day) + pyr + city(0, W, fl + 20, 3, 74, '#8d8d8d')
    sky += g(rect(0, 0, W, H, '#2c2c2c'), dark(.93)) + g(stars, dark(1))
    # the sign: a beam out of the city, and a shop in the clouds
    (qx, qy, qr), (bx, by) = sign
    a = math.atan2(qy - by, qx - bx)
    ox, oy = math.cos(a + math.pi / 2) * qr * .93, math.sin(a + math.pi / 2) * qr * .93
    beam = shape(poly([(bx - 7, by), (bx + 7, by), (qx + ox, qy + oy), (qx - ox, qy - oy)] if ox > 0 else [(bx + 7, by), (bx - 7, by), (qx + ox, qy + oy), (qx - ox, qy - oy)]), SPOT)
    grow = p.track([(0, 'opacity:0;transform:scale(.02)'), (CALL, 'opacity:0;transform:scale(.02)'), (CALL + .02, 'opacity:.55;transform:scale(.02)'), (CALL + .5, 'opacity:.55;transform:scale(1)'), (T, 'opacity:.55;transform:scale(1)')], 'ease-out', origin=(bx, by))
    sway = p.loop(5, [(0, 'transform:rotate(-1.2deg)'), (.5, 'transform:rotate(1.2deg)'), (1, 'transform:rotate(-1.2deg)')], (bx, by))
    call = g(g(beam, grow) + g(circ(qx, qy, qr, SPOT, 5) + g(shop(), at=f'translate({qx} {qy}) scale({n(qr / 84)})'), p.slam(CALL + .42, (qx, qy), .2, 0)), sway)
    near = minaret(int(sx + 118), fl + 18, 210) + dome(int(sx + 178), fl + 18, 36) + minaret(int(sx + 240), fl + 18, 168) + city(0, W, fl + 20, 12, 58, INK)
    lights = ''.join(g(w, p.appear(.01 + i * 1.1)) for i, w in enumerate(windows(0, W, fl + 20, 12, 58, 5, 5)))
    return sky + call + near + lights + ledge + g(rect(0, H - 60, W, 60, INK), dark(.55)) + sitter(p, *man) + words


def closeup(p, W, H, at, k, say):
    """First the eyes. Then the answer."""
    (cx, cy), (bx, by) = at, say
    z = 'transform:scale({})'.format
    pull = p.track([(0, z(2.3)), (LOOK, z(2.3)), (LOOK + 1.5, z(2.45)), (LOOK + 1.68, z(.95)), (LOOK + 1.8, z(1)), (LEAP, z(1.05)), (T, z(1.05))], rest=z(1), origin=(cx, cy))
    him = g(g(bust(p, 'dev', 'keen', -1.2, True), at=f'translate({cx} {cy}) scale({k})'), pull)
    halo = circ(cx, cy, 190 * k, SPOT)
    s = 'transform:translateY({}px)'.format
    h = H * .33
    bar = lambda y, d: g(rect(0, y, W, h, INK), p.track([(0, s(0)), (LOOK + 1.5, s(0)), (LOOK + 1.7, s(d)), (T, s(d))]))
    out = rect(0, 0, W, H, SPOT) + focus(cx, cy, 200 * k, 1150, 84, 21, .022) + halo + him + bar(0, -h - 10) + bar(H - h, h + 10)
    return out + g(shape(burst(bx, by, 192, 112, 19, .17, 5), PAPER, 6) + text("THEN IT'S\nNOT THE END.", bx, by - 6, 35, slant=.08), p.slam(LOOK + 2.1, (bx, by), 1.8))


def leaper(p):
    """Off the roof, facing left, the pen drawn like a sword."""
    wave = p.loop(1.5, [(0, 'transform:rotate(-5deg) scaleY(1)'), (.5, 'transform:rotate(5deg) scaleY(1.15)'), (1, 'transform:rotate(-5deg) scaleY(1)')], (-16, -104))
    scarf = g(shape('M-26-110Q30-150 84-122T196-146Q200-128 188-116Q130-92 80-104T-20-94z', SPOT, 4) + shape('M-24-104Q24-116 70-88T168-92Q168-76 154-70Q104-62 62-74T-20-92z', SPOT, 4)
              + ink(([(0, -114), (50, -124), (100, -108)], 3, 'both'), ([(110, -112), (150, -118), (182, -130)], 3, 'both'), ([(10, -98), (56, -86), (110, -76)], 3, 'both')), wave)
    shoe = lambda x, y, r_: g(shape('M-14-12Q-16 8-30 12Q-40 16-38 22H16Q20 2 12-12z', INK, 4, PAPER) + rect(-39, 18, 56, 7, PAPER, 2.5, 3), at=f'translate({x} {y}) rotate({r_})')
    legs = shoe(112, 14, -78) + solid([([(4, 0), (56, 32), (108, 18)], 21, 11)], INK, 4) + shoe(-78, 62, 14) + solid([([(-2, 2), (-66, -8), (-78, 54)], 22, 11)], INK, 4)
    far = solid([([(-12, -80), (34, -66), (52, -26)], 15, 10)], INK, 4) + circ(54, -18, 10, PAPER, 4)
    body = solid([([(2, 2), (-12, -42), (-22, -82)], 24, 29)], INK, 4)
    folds = ink(([(6, -14), (-8, -8), (-22, -10)], 4, 'both'), ([(8, -40), (4, -58), (8, -74)], 3.5, 'both'), ([(-40, -46), (-26, -30), (-8, -28)], 3.5, 'both'), ([(-18, 2), (-44, -4), (-64, -6)], 3.5, 'both'), ([(24, 8), (44, 22), (60, 26)], 3.5, 'both'), fill=PAPER)
    rnd = random.Random(4)
    locks = [(-30 + math.cos(a) * 31, -146 + math.sin(a) * 31) for a in [math.radians(q) for q in range(-128, 78, 21)]]
    hair_ = ''.join(circ(x, y, 12, PAPER) for x, y in locks) + circ(-26, -145, 33, PAPER) + ''.join(circ(x, y, 8.5, INK) for x, y in locks) + circ(-26, -145, 30, INK)
    hair_ += ink(*[coil(x, y, rnd.uniform(5, 7), rnd.uniform(0, 6), 1.1, 2) for x, y in locks[1:8] + [(-22, -160), (-8, -146), (-34, -166)]], fill='#8d8d8d')
    face = shape(poly(curve([(-46, -164), (-56, -154), (-57, -147), (-66, -136), (-58, -132), (-58, -118), (-44, -108), (-24, -112), (-18, -134), (-28, -160)], 5, True)), PAPER, 4)
    face += shape(poly(curve([(-58, -124), (-58, -112), (-46, -103), (-26, -106), (-16, -124), (-20, -142), (-28, -140), (-32, -126), (-46, -122)], 4, True)), INK) + ink(([(-54, -154), (-46, -157), (-36, -154)], 5, 'both'), ([(-52, -146), (-47, -148), (-41, -145)], 5, 'both')) + ink(([(-57, -117), (-50, -117), (-45, -119)], 2.6, 'both'), fill=PAPER)
    phones = f'<path d="M-20-134Q-10-176-44-181" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M-20-134Q-10-176-44-181" fill="none" stroke="{SPOT}" stroke-width="6.5" stroke-linecap="round"/>' + circ(-19, -138, 11, SPOT, 4, 14)
    hood = solid([([(-2, -112), (16, -98), (8, -80)], 11, 13)], INK, 4)
    pen = g(g(shape('M0 0L9-34Q14-46 24-50L36-38Q34-26 22-20zM22-52L38-36L128-138Q136-152 128-160Q118-168 106-158z', PAPER, 12, PAPER) + PEN, at='rotate(98) scale(1.15)'), at='translate(-186 -206)')
    arm = solid([([(-30, -78), (-72, -92), (-104, -134)], 16, 10)], INK, 4) + circ(-108, -141, 11, PAPER, 4) + ink(([(-116, -146), (-108, -148), (-100, -144)], 2.6, 'both'), ([(-117, -140), (-109, -141), (-100, -138)], 2.6, 'both'))
    knot = shape('M-46-104Q-26-86 0-104L2-88Q-24-70-48-88z', SPOT, 4)
    return scarf + far + legs + hood + body + folds + hair_ + face + phones + knot + pen + arm


def leap(p, W, H, disc, k, tbc, ar):
    """Across the sign, over the city, and on to the next one."""
    x, y, r = disc
    rnd = random.Random(3)
    stars = ''.join(circ(rnd.uniform(24, W - 24), rnd.uniform(24, H * .7), rnd.uniform(1.4, 3), PAPER) for _ in range(46))
    s = 'transform:translate({}px,{}px) rotate({}deg)'.format
    slow = lambda a, b: p.track([(0, f'transform:translateX({a}px)'), (LEAP, f'transform:translateX({a}px)'), (T, f'transform:translateX({b}px)')], rest='transform:translateX(0px)')
    fly = p.track([(0, s(W, 170, 16)), (LEAP + .25, s(W, 170, 16)), (LEAP + .75, s(14, -6, -3)), (LEAP + 1.0, s(0, 0, 0)), (T, s(-26, 6, -3))], rest=s(0, 0, 0), origin=(x, y))
    fl = H - 10
    beam = g(shape(poly([(x + r * .5, fl), (x + r * .62, fl), (x + r * .97, y), (x - r * .97, y)]), SPOT), extra=' opacity=".45"')
    out = rect(0, 0, W, H, '#2c2c2c') + stars + beam + circ(x, y, r, SPOT, 5) + g(shop('#e6b800', SPOT), at=f'translate({x} {y - r * .08:.0f}) scale({n(r / 74)})')
    out += g(city(-90, W + 90, fl, 21, int(H * .24), '#5a5a5a'), slow(-40, 20)) + g(minaret(int(W * .74), fl, 230) + dome(int(W * .84), fl, 44) + city(-90, W + 90, fl, 33, int(H * .17), INK, True), slow(-80, 40))
    air = g(rush(x - 60, y - 120, W - x + 160, 220, 20, 5, 8, PAPER, 7), p.appear(LEAP + .4, LEAP + 1.3))
    out += air + g(g(leaper(p), at=f'translate({x + 26} {y + 66}) scale({k})'), fly)
    big = W > 800
    out += g(sfx(p, 'WHOOSH!', W - (170 if big else 200), 120 if big else 92, 78 if big else 70, LEAP + .6, PAPER, -8), p.appear(LEAP, NEXT))
    return out + g(ar, p.slam(NEXT, (140, 100), 2.4, 8)) + g(tbc, p.slide(NEXT + .6, -560, 0))


def scene(p, W, H, sun, man, sign, words, close, disc, k, tbc, ar):
    say = ''
    for t, end, s, col, bg in words:
        x, y = 34, 34
        say += g(g(caption(s, x, y, 26, bg, col, anchor='start'), p.pop(t, (x + 80, y + 30))), p.appear(t, end))
    z = 'transform:scale({})'.format
    push = p.track([(0, z(1)), (LOOK, z(1.05)), (T, z(1.05))], origin=(W * .6, H * .5))
    out = g(g(rooftop(p, W, H, sun, man, sign, ''), push) + say, p.appear(0, LOOK)) + g(closeup(p, W, H, *close), p.appear(LOOK, LEAP)) + g(leap(p, W, H, disc, k, tbc, ar), p.appear(LEAP))
    p.add(rect(1, 1, W - 2, H - 2, PAPER, 0, 10), p.panel([(14, 14), (W - 14, 14), (W - 14, H - 14), (14, H - 14)], out))


def continued(p, x, y, size):
    s = 'transform:translateX({}px)'.format
    nudge = p.loop(1.4, [(0, s(0)), (.5, s(-12)), (1, s(0))])
    w = width('TO BE CONTINUED', size, 'hit', 1)
    d = shape(poly([(x - 34, y - size * .62), (x + 8, y - size * 1.3), (x + 8, y - size * 1.08), (x + w + 40, y - size * 1.08), (x + w + 28, y + size * .3), (x + 8, y + size * .3), (x + 8, y + size * .1 + 4)]), INK, 5, PAPER)
    return g(d + text('TO BE CONTINUED', x + 14, y - size * .06, size, 'hit', 'start', SPOT, .12, 1), nudge)


DESC = ('The last scene. The hero sits on a rooftop, seen from behind, scarf in the wind, and watches the sun set over a city of minarets and pyramids. The stores are live, and from listing to shipping, the warehouse runs as one. Night falls: the end? '
        'Then a beam lights the sky with the sign of a little shop. Somebody needs a store! His eyes: then it is not the end. He leaps off the roof across the sign, pen drawn like a sword. To be continued.')

if __name__ == '__main__':
    WORDS = [(.4, NIGHT, 'THE STORES ARE LIVE.\nFROM LISTING TO SHIPPING,\nTHE WAREHOUSE RUNS AS ONE.', INK, PAPER), (END, CALL, 'THE END...?', PAPER, INK), (CALL + .9, LOOK, 'SOMEBODY OUT THERE\nNEEDS A STORE!', INK, SPOT)]
    ar = lambda p, x, y, z: g(text(arabic('يتبع'), x, y, z, 'ar', fill=PAPER, edge=18, edgec=INK), p.loop(3, [(0, 'transform:rotate(-3deg)'), (.5, 'transform:rotate(3deg)'), (1, 'transform:rotate(-3deg)')], (x, y - 20)))
    p = Page(1000, 440, DESC, T, 1)
    scene(p, 1000, 440, (430, 200, 118), (770, 176, .74), ((510, 128, 84), (300, 372)), WORDS, ((660, 200), 1.12, (228, 210)), (520, 206, 172), 1.06, continued(p, 60, 412, 46), ar(p, 150, 118, 96))
    p.save('../end.svg')
    p = Page(620, 640, DESC, T, 1)
    scene(p, 620, 640, (330, 300, 120), (420, 372, .74), ((176, 230, 92), (90, 566)), WORDS, ((390, 372), 1.16, (212, 128)), (366, 306, 196), 1.08, continued(p, 62, 612, 46), ar(p, 122, 112, 88))
    p.save('../end-small.svg')
