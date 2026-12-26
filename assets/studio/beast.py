"""The battle, in five beats: the roar, the argument, the look, the technique, the cut."""
from cover import caption
from hero import *

T = 22
ROAR, ARGUE, LUNGE, LOOK, MOVE, BACK, HIT = .9, 2.6, 4.4, 5.6, 8.1, 10.7, 11.9
CUTS = (HIT - .8, HIT - .4, HIT)           # three strokes; only the last one flashes
HEADS = [('SALLA', '3 31 5 0', 105, 92), ('ZID', '12 2 40 9', 285, 74), ('NOON', '0 18 0 7', 468, 96), ('AMAZON', '27 6 99 14', 200, 340), ('TRENDYOL', '8 0 8 52', 388, 336)]
TICKS = (0, 1.5, 2.5, 3.6, HIT)            # the numbers will not hold still


def fighter(p):
    """Mid-lunge towards the left: solid black figure, his own face, a pen the size of a spear."""
    limbs = [([(776, 224), (800, 262), (826, 306)], 58, 'flat'), ([(822, 300), (764, 322), (742, 356), (712, 392)], 34, 'flat'), ([(824, 304), (878, 332), (930, 330), (962, 346)], 32, 'flat'),
             ([(784, 230), (744, 262), (712, 254)], 27, 'flat'), ([(790, 236), (770, 282), (722, 274)], 25, 'flat')]
    d = ''.join(stroke(*l) for l in limbs)
    coat = spikes([(800, 214), (870, 226), (980, 196), (930, 246), (1004, 262), (932, 284), (984, 316), (900, 306), (860, 340), (800, 300)], .1)
    flap = p.loop(.9, [(0, 'transform:rotate(-1.5deg) scaleX(1)'), (.5, 'transform:rotate(2.5deg) scaleX(1.05)'), (1, 'transform:rotate(-1.5deg) scaleX(1)')], (800, 260))
    pen = g(PEN, at='translate(600 402) rotate(12) scale(1.62)')
    shoe = (shape('M-20-14Q-6-20 6-14L12 0Q30 2 34 14V20H-22Z', PAPER, 4) + shape('M-24 16H36V25H-24z', SPOT, 3.5) + ink(([(2, -8), (12, -4)], 3, 'flat'), ([(8, -2), (18, 2)], 3, 'flat'), ([(-18, 2), (-4, 6), (2, 14)], 3, 'both')))
    feet = g(shoe, at='translate(700 398) scale(-1 1) rotate(-24)') + g(shoe, at='translate(970 352) scale(-1 1) rotate(-64)')
    fist = shape(blob([(-15, -12), (0, -17), (14, -12), (18, 2), (12, 15), (-4, 17), (-17, 8)]), PAPER, 4) + ink(([(-15, -5), (-4, -6), (2, -2)], 3, 'both'), ([(-16, 2), (-4, 2), (3, 5)], 3, 'both'), ([(-13, 9), (-3, 9), (3, 12)], 3, 'both'), ([(4, -14), (10, -4), (6, 4)], 3, 'both'))
    cuff = ink(([(724, 240), (730, 268)], 5, 'flat'), ([(734, 262), (738, 288)], 5, 'flat'), fill=SPOT)
    halo = ''.join(f'<path d="{blob(q)}" fill="{PAPER}" stroke="{PAPER}" stroke-width="56" stroke-linejoin="round"/>' for q in (RIM + EDGE, SKIN))
    grim, glad = g(head(p, 'dev', 'fierce', 1), p.appear(0, HIT + .1)), g(head(p, 'dev', 'keen'), p.appear(HIT + .1))
    face = g(g(halo + grim + glad, at='translate(-625 -425)'), at='translate(784 146) rotate(-7) scale(-.215 .215)')
    wave = p.loop(.8, [(0, 'transform:rotate(-3deg)'), (.5, 'transform:rotate(5deg) scaleX(1.06)'), (1, 'transform:rotate(-3deg)')], (812, 220))
    scarf = (g(shape('M806 214Q850 196 884 212T952 196Q960 208 950 216Q918 236 878 230T808 238z', SPOT, 4) + ink(([(830, 218), (870, 220), (920, 212)], 3, 'both')), wave)
             + shape('M756 212Q788 236 822 208L828 226Q796 254 760 234z', SPOT, 4) + ink(([(768, 228), (794, 238), (816, 226)], 3, 'both')))
    return (g(shape(coat, INK, 5, PAPER) + ink(([(830, 238), (880, 246), (950, 224)], 3, 'both'), ([(830, 266), (890, 272), (970, 264)], 3, 'both'), fill=PAPER), flap) + feet + pen + shape(d, INK, 6, PAPER) + shape(d, INK)
            + ink(([(786, 250), (804, 284), (818, 300)], 2.6, 'both'), ([(770, 326), (752, 350), (730, 378)], 2.6, 'both'), ([(850, 322), (890, 336), (930, 334)], 2.6, 'both'), ([(756, 262), (776, 262), (790, 252)], 2.6, 'both'), fill=PAPER)
            + cuff + g(fist, at='translate(706 256) rotate(-30)') + g(fist, at='translate(718 278) rotate(-30)') + face + scarf)


def monster(p, i, name, nums, x, y, t):
    """One head on a long neck, with a price tag that lies until the hit."""
    before, after = p.appear(0, t), p.appear(t)
    neck = [(x - 204 + i * 8, 1000), (x - 196 + i * 5, y + 560), (x - 186 + i * 2, y + 420), (x - 170, y + 300), (x - 140, y + 210 - (i % 2) * 30), (x - 96, y + 118), (x - 74, y + 40), (x - 28, y + 6)]
    nk = shape(stroke(neck, 62, 'flat'), INK, 4, PAPER) + ink(*[([(neck[3][0] - 26 + k * 8, neck[3][1] + 36 - k * 34), (neck[3][0] - 2 + k * 8, neck[3][1] + 28 - k * 34)], 4, 'both') for k in range(4)], fill=PAPER)
    mad = shape('M2-24L34-12L10-6z', SPOT) + ink(([(16, -20), (18, -8)], 4, 'both')) + ink(([(-4, -30), (18, -24), (40, -12)], 5, 'both'), fill=PAPER)
    calm = ink(([(0, -10), (14, -22), (30, -10)], 6, 'both'), fill=SPOT)
    skull = (shape('M-26-28L-92-66L-46-6zM-4-36L-48-90L14-36z', INK, 4, PAPER) + g(shape('M-34 22L-6 22L14 16L56 22C60 32 50 42 34 42C6 46-22 48-34 22z', INK, 4, PAPER) + shape('M50 23L45 13L40 22zM34 21L29 11L24 19z', PAPER), '@JAW@')
             + shape('M-54 14C-60-26-22-48 8-38C32-32 54-24 70-12C76-4 74 6 64 8L14 10L-6 22L-30 36z', INK, 4, PAPER)
             + shape('M62 7L56 20L50 8zM46 9L40 21L34 9zM30 10L24 22L18 10z', PAPER) + circ(60, -9, 3, PAPER))
    jaw = p.track([(0, 'transform:rotate(0deg)')] + [(q + d, f'transform:rotate({a}deg)') for q, top in ((ROAR, 17), (ARGUE + i * .12, 10), (LUNGE, 20)) for d, a in ((0, 0), (.1, top), (.35, top * .7), (.75, top * .8), (1, 0))] + [(T, 'transform:rotate(0deg)')], origin=(-20, 20))
    w = 108
    tag = lambda v, c: (g(rect(-w / 2, 0, w, 82, INK, r=4), at='translate(6 7)') + rect(-w / 2, 0, w, 82, c, 4, 4) + rect(-w / 2, 0, w, 27, INK, r=3)
                        + text(name, 0, 21, 20, 'hit', fill=PAPER, track=1) + text(v, 0, 73, 46, 'hit', slant=.08))
    swing = p.loop(1.9 + i * .17, [(0, 'transform:rotate(-5deg)'), (.5, 'transform:rotate(5deg)'), (1, 'transform:rotate(-5deg)')], (0, 0))
    signs = g(g(ink(([(0, -44), (0, 4)], 3.5, 'flat')) + ''.join(g(tag(v, PAPER), p.appear(a, min(b, t))) for v, a, b in zip(nums.split(), TICKS, TICKS[1:])) + g(g(tag('12', SPOT), p.pop(t, (0, 40))), after), swing), at='translate(30 74)')
    sway = p.loop(3.1 + i * .37, [(0, 'transform:translate(0,0) rotate(0deg)'), (.5, f'transform:translate({6 - i * 2}px,-9px) rotate(-3deg)'), (1, 'transform:translate(0,0) rotate(0deg)')], (x - 60, y + 120))
    skull = skull.replace('@JAW@', jaw)
    return g(nk, sway), g(g(skull + g(mad, before) + g(calm, after) + signs, at=f'translate({x} {y})'), sway)


def during(p, a, b, at=None, scale=2.2, rot=-8):
    """Slams in at a, is gone at b."""
    s = 'opacity:{};transform:scale({}) rotate({}deg)'.format
    if not at:
        return p.appear(a, b)
    return p.track([(0, s(0, scale, rot)), (a, s(0, scale, rot)), (a + .04, s(1, scale, rot)), (a + .18, s(1, .94, 0)), (a + .28, s(1, 1, 0)), (b, s(1, 1.03, 0)), (b + .02, s(0, 1.03, 0)), (p.T, s(0, 1, 0))], origin=at)


def shout(p, words, x, y, size, a, b, fill=PAPER, rot=-7):
    return g(g(text(words, x, y, size, 'hit', fill=fill, slant=.16, edge=size * .2, edgec=INK, track=2), at=f'rotate({rot} {x} {y})'), during(p, a, b, (x, y - size * .3)))


def big_eye(p, hl):
    """An eye drawn at the size it is seen. Inner corner on the left, half shut."""
    lid = [(-122, 30), (-84, -6), (-20, -32), (56, -28), (128, 6)]
    low = [(128, 6), (84, 32), (16, 44), (-58, 42), (-122, 30)]
    white = poly(curve(lid, 6) + curve(low, 6))
    cx, cy = -4, -2
    ring = [([(cx + math.cos(a) * 20, cy + math.sin(a) * 22), (cx + math.cos(a) * 41, cy + math.sin(a) * 44)], 3.6, 'both') for a in (i / 20 * math.tau for i in range(20))]
    iris = circ(cx, cy, 48, INK, ry=51) + circ(cx, cy + 3, 41, '#4a4a4a', ry=44) + ink(*ring, fill='#8c8c8c') + circ(cx, cy, 21, INK, ry=24)
    shade = shape(poly(curve(lid, 6) + curve([(128, 16), (56, -6), (-20, -10), (-84, 14), (-122, 34)], 6)), INK, extra=' opacity=".82"')
    light = circ(cx + 17 * hl, cy + 1, 11, PAPER, ry=13) + circ(cx - 17 * hl, cy + 25, 5.5, PAPER)
    lash = [([(66 + k * 15, -26 + k * 7.5), (78 + k * 16, -33 + k * 8), (86 + k * 17, -42 + k * 9)], 7, 'out') for k in range(4)]
    under = [([(-70, 58), (0, 66), (76, 52)], 5, 'both'), ([(-30, 80), (30, 82), (84, 68)], 4, 'both'), ([(134, 22), (156, 32), (172, 48)], 5, 'both'), ([(140, 8), (164, 12), (186, 24)], 4.5, 'both')]
    crease = [([(-104, -12), (-40, -52), (40, -54), (112, -26)], 6, 'both')]
    top, base = [(-136, -30), (-70, -68), (20, -98), (110, -104), (196, -70)], [(196, -70), (112, -74), (26, -56), (-58, -20), (-128, 12), (-144, -6)]
    rnd, hairs = random.Random(8), []
    for i, (x, y) in enumerate(curve(top, 7)[:-3]):
        t = i / 28
        hairs.append(([(x - 6, y + 20 - 8 * t), (x + 10, y + 3), (x + 34 + 8 * t, y - 8 + 14 * t)], rnd.uniform(7, 10), 'out', 3))
    lit = [([(x, y), (x + 20, y - 10), (x + 42, y - 14)], 3, 'both', 3) for x, y in ((-96, -28), (-60, -46), (-22, -58), (18, -74), (58, -80), (-40, -34), (4, -60))]
    return (g(shape(white, PAPER) + iris + shade + light, extra=p.clip(white)) + ink((lid, 19, 'both'), (low, 6, 'both'), *lash, *under, *crease)
            + shape(poly(curve(top, 6) + curve(base, 4)), INK) + ink(*hairs) + ink(*lit, fill='#777'))


def stare(p):
    """The bridge of the nose sits at the origin; he faces left."""
    rnd = random.Random(5)
    face = [(-338, -190), (-332, -110), (-346, -52), (-330, 0), (-322, 60), (-344, 190)]
    skin = poly(curve(face, 5) + [(700, 190), (700, -190)])
    hatch = [([(-318 + k * 13, 60 + k * 5), (-300 + k * 13, 96 + k * 3), (-290 + k * 13, 150)], 4.5, 'both') for k in range(12)]
    hatch += [([(-40 - k * 9, 20 + k * 11), (-62 - k * 9, 44 + k * 11), (-76 - k * 8, 74 + k * 11)], 4.5, 'both') for k in range(8)]
    lines = [([(-6, -46), (-26, -8), (-22, 40), (-46, 120), (-58, 190)], 10, 'both'), ([(4, -86), (18, -60), (12, -28)], 8, 'both'), ([(-24, -92), (-30, -64), (-20, -36)], 7, 'both'), ([(40, -110), (46, -92), (38, -74)], 5, 'both')]
    side = circ(446, -90, 46, INK) + circ(462, -20, 40, INK) + circ(470, 46, 30, INK) + rect(456, -190, 300, 380, INK) + ink(*[coil(x, y, q, rnd.uniform(0, 6), 1.3, 6) for x, y, q in ((446, -92, 26), (464, -20, 22), (500, -60, 25), (508, 14, 22), (478, 48, 17))], fill='#d9d9d9')
    return (shape(skin, PAPER) + ink(*hatch) + ink((face, 13, 'flat')) + ink(*lines) + g(big_eye(p, -1), at='translate(-196 16) scale(-.78 .96)') + g(big_eye(p, 1), at='translate(188 10)') + side)


def the_look(p, W, H):
    """Everything stops. Only the eyes."""
    mid, hh = H * .5, 118 if W > 800 else 104
    band = [(0, mid - hh + 26), (W, mid - hh - 26), (W, mid + hh - 26), (0, mid + hh + 26)]
    k, px, py = (1.06, W * .555, mid - 2) if W > 800 else (.82, W * .5, mid - 2)
    push = p.track([(0, 'transform:scale(1)'), (LOOK, 'transform:scale(1)'), (MOVE, 'transform:scale(1.13)'), (p.T, 'transform:scale(1.13)')], origin=(px, py))
    eyes_ = g(g(stare(p), at=f'translate({n(px)} {n(py)}) scale({k})'), push)
    lines = shape(poly(band), SPOT) + rush(0, mid - hh - 20, W, hh * 2 + 40, 34, 14, -3, INK, 13)
    s = 'transform:translateX({}px)'.format
    slide = p.track([(0, s(W + 40)), (LOOK + .02, s(W + 40)), (LOOK + .2, s(-14)), (LOOK + .3, s(0)), (p.T, s(0))])
    star = 'M0-46Q4-4 46 0Q4 4 0 46Q-4 4-46 0Q-4-4 0-46z'
    gx, gy = px + 214 * k, py + 22 * k
    o = 'opacity:{};transform:scale({}) rotate({}deg)'.format
    gl = g(g(shape(star, PAPER, 5), at=f'translate({n(gx - 18)} {n(gy - 14)})'), p.track([(0, o(0, .1, 0)), (LOOK + 1.5, o(0, .1, 0)), (LOOK + 1.62, o(1, 1.3, 40)), (LOOK + 1.95, o(1, .9, 80)), (LOOK + 2.15, o(0, .1, 110)), (p.T, o(0, .1, 110))], origin=(gx - 18, gy - 14)))
    bx, by = (150, mid + 166) if W > 800 else (128, mid + hh + 74)
    say = g(shape(burst(bx, by, 108, 56, 17, .2, 5), PAPER, 5) + text('ENOUGH.', bx, by + 13, 35, slant=.08), during(p, LOOK + .75, MOVE, (bx, by), 1.9))
    inner = g(lines + eyes_ + gl, extra=p.clip(poly(band)))
    edge = f'<path d="M0 {n(band[0][1])}L{W} {n(band[1][1])}M{W} {n(band[2][1])}L0 {n(band[3][1])}" stroke="{PAPER}" stroke-width="9" fill="none"/>'
    return g(rect(0, 0, W, H, INK) + rush(0, 0, W, H, 30, 3, -3, '#4a4a4a', 5) + g(inner + edge, slide) + say, p.appear(LOOK, MOVE))


def the_technique(p, W, H):
    """Every hero names the move first."""
    big = W > 800
    cx, cy = (W * .5, H * .5)
    rays = p.boil([focus(cx, cy, 210, 1100, 70, s, .03, .75, SPOT) for s in (61, 62)], 1)
    spin = p.track([(0, 'transform:scale(1)'), (MOVE, 'transform:scale(1)'), (BACK, 'transform:scale(1.18)'), (p.T, 'transform:scale(1.18)')], origin=(cx, cy))
    s = 'transform:translate({}px,{}px)'.format
    charge = p.track([(0, s(260, -260)), (MOVE + .1, s(260, -260)), (MOVE + .45, s(-8, 8)), (MOVE + .6, s(0, 0)), (BACK, s(-16, 16)), (p.T, s(-16, 16))])
    px, py, pk = (640, 520, 3.1) if big else (330, 860, 3)
    pen = g(g(shape('M0 0L9-34Q14-46 24-50L36-38Q34-26 22-20zM22-52L38-36L128-138Q136-152 128-160Q118-168 106-158z', SPOT, 22, SPOT) + PEN, at=f'translate({px} {py}) scale({pk})'), charge)
    rows = [('SINGLE', 104), ('SOURCE', 104), ('OF TRUTH!', 104)] if big else [('SINGLE', 118), ('SOURCE', 118), ('OF TRUTH!', 118)]
    x, y = (58, 196) if big else (46, 236)
    title = g(shape(poly([(x - 14, y - 160), (x + 300, y - 168), (x + 292, y - 122), (x - 20, y - 114)]), SPOT) + text('SECRET TECHNIQUE', x + 138, y - 129, 33, 'hit', slant=.12, track=1.2), during(p, MOVE + .25, BACK, (x + 140, y - 140), 1.8))
    for i, (w, z) in enumerate(rows):
        yy = y + i * z * 1.04
        title += g(text(w, x, yy, z, 'hit', 'start', PAPER, .14, 2, 20, INK), during(p, MOVE + .65 + i * .4, BACK, (x + 180, yy - 30), 2.4, 4))
    return g(rect(0, 0, W, H, INK) + g(rays, spin) + pen + title, p.appear(MOVE, BACK))


def scene(p, W, H, hero_at, sync_at, cap1, cap2, spots):
    pts = [(14, 14), (W - 14, 14), (W - 14, H - 14), (14, H - 14)]
    hx, hy, hk = hero_at
    s = 'transform:translate({}px,{}px)'.format
    bg = shape(poly(pts), PAPER) + rect(0, 0, W, H, 'url(#t1)') + p.boil([focus(330, 260, 330, 1100, 100, q, .02, .8) for q in (41, 42, 43)], .42)
    gloom = g(rect(0, 0, W, H, '#8f8f8f') + rect(0, 0, W, H, 'url(#t2)') + focus(330, 260, 330, 1100, 80, 44, .03, .8), p.appear(0, HIT))       # the sky clears when he lands the last one
    parts = [monster(p, i, *HEADS[i], HIT + .35 + (4 - i) * .16) for i in range(5)]
    # the beast leans in to roar, strikes, and is thrown back by every cut
    reach = 104 if W > 800 else 46
    st = [(0, s(0, 0)), (ROAR - .25, s(-22, 6)), (ROAR, s(26, -4)), (ROAR + 1.2, s(20, 0)), (ARGUE, s(0, 0)), (LUNGE - .3, s(-46, 10)), (LUNGE, s(reach, 0)), (LUNGE + .35, s(reach * .85, 0)), (LOOK, s(reach * .7, 0)), (BACK, s(0, 0))]
    for i, q in enumerate(CUTS):
        st += [(q, s(-8 * i, 0)), (q + .07, s(-34 - 12 * i, 8)), (q + .3, s(-14 - 8 * i, 0))]
    st += [(HIT + .9, s(0, 0)), (p.T, s(0, 0))]
    beasts = g(''.join(a for a, _ in parts) + ''.join(b for _, b in parts), p.track(st))
    dash = p.track([(0, s(128, -14)), (LUNGE - .1, s(116, -14)), (LUNGE, s(84, -4)), (LUNGE + .1, s(140, -4)), (LUNGE + .5, s(132, -2)), (LOOK, s(126, -2)), (BACK, s(130, -10)), (BACK + .15, s(166, -20)), (CUTS[0] - .02, s(176, -24)), (CUTS[0] + .06, s(-40, 6)), (CUTS[1] - .1, s(40, -34)), (CUTS[1] + .05, s(-58, 12)), (CUTS[2] - .12, s(66, -50)), (CUTS[2] + .04, s(-30, 10)), (HIT + .3, s(0, 0)), (p.T, s(0, 0))])
    air = p.loop(2.6, [(0, s(0, 0)), (.5, s(0, -7)), (1, s(0, 0))])
    trail = g(rush(hx + 620 * hk, hy + 150 * hk, 520 * hk, 260 * hk, 14, 6, 0, INK, 12), p.appear(CUTS[0]))
    man = g(trail + g(g(fighter(p), at=f'translate({hx} {hy}) scale({hk})'), air), dash)
    arcs, o = '', 'opacity:{};transform:scale({})'.format
    for d, q, org in (('M820-30C430 10 170 190 30 510C210 270 470 90 820-30z', CUTS[0], (760, 10)), ('M-30 10C290 30 540 220 770 540C510 300 260 120-30 10z', CUTS[1], (10, 40)), ('M850 170C500 90 200 170-40 340C220 240 500 178 850 170z', CUTS[2], (800, 180))):
        arcs += g(shape(d, SPOT, 9), p.track([(0, o(0, .3)), (q - .02, o(0, .3)), (q, o(1, .4)), (q + .12, o(1, 1)), (q + .26, o(1, 1.03)), (q + .42, o(0, 1.08)), (p.T, o(0, 1))], rest='opacity:0', origin=org))
    flash = g(rect(0, 0, W, H, PAPER), p.track([(0, 'opacity:0'), (HIT, 'opacity:0'), (HIT + .02, 'opacity:1'), (HIT + .1, 'opacity:1'), (HIT + .4, 'opacity:0'), (p.T, 'opacity:0')]))
    sx, sy, sz = sync_at
    sync = g(g(text('SYNC!', sx, sy, sz, 'hit', fill=SPOT, slant=.16, edge=20, edgec=INK, track=3), at=f'rotate(-7 {sx} {sy})'), p.slam(HIT + 1.35, (sx, sy - 30), 2.8, 12))
    rx, ry, cx, cy = spots['roar'] + spots['clang']
    noise = shout(p, 'GRAAAH!', rx, ry, 68 if W > 800 else 92, ROAR, ARGUE - .1) + shout(p, 'CLANG!', cx, cy, 62 if W > 800 else 78, LUNGE + .04, LOOK, SPOT, 8)
    for words, (x, y, w), tail, a in ((spots.get('sold', 'SOLD OUT!'), spots['b1'], spots['t1'], ARGUE), ('NO, 8!', spots['b2'], spots['t2'], ARGUE + .65)):
        noise += g(bubble(x, y, w, 46 if '\n' in words else 32, tail) + text(words, x, y - (6 if '\n' in words else -9), 26), during(p, a, LUNGE - .1, tail, .3, 0))
    x, y, w = spots['b3']
    calm = g(bubble(x, y, w, 27, spots['t3']) + text('FINALLY.', x, y + 8, 22), p.pop(HIT + 3.1, spots['t3']))
    c1 = g(caption('ONE PRODUCT.\nFIVE STOCK COUNTS.', *cap1, 25, PAPER, INK, 12, 'end'), p.track([(0, 'opacity:0'), (.3, 'opacity:0'), (.32, 'opacity:1'), (LUNGE - .1, 'opacity:1'), (LUNGE - .08, 'opacity:0'), (p.T, 'opacity:0')]))
    c2 = g(caption('ONE NUMBER, EVERYWHERE.', *cap2, 25, SPOT, INK, 12, 'end'), p.appear(HIT + 2.2))
    z = 'transform:translate({}px,{}px) scale({})'.format     # the camera: a slow push in, and a knock for every blow
    cam = [(0, z(0, 0, 1)), (ROAR, z(0, 0, 1.01))]
    for q, a, k in ((ROAR, 7, 1.03), (LUNGE, 11, 1.07), (CUTS[0], 7, 1.02), (CUTS[1], 9, 1.02), (HIT, 14, 1.02)):
        if q == CUTS[0]:
            cam += [(LOOK, z(0, 0, 1.08)), (BACK, z(0, 0, 1)), (q - .01, z(0, 0, 1.03))]
        cam += [(q + .05, z(-a, a * .6, k)), (q + .11, z(a * .9, -a * .7, k)), (q + .17, z(-a * .6, -a * .4, k)), (q + .24, z(a * .4, a * .3, k)), (q + .32, z(0, 0, k))]
    shake = p.track(cam + [(HIT + .9, z(0, 0, 1)), (p.T, z(0, 0, 1))], origin=(W * .4, H * .45))
    p.add(rect(1, 1, W - 2, H - 2, PAPER, 0, 10), p.panel(pts, g(bg + gloom + beasts + man + arcs + noise + sync + calm, shake) + flash + c1 + c2 + the_look(p, W, H) + the_technique(p, W, H)))


DESC = ('A manga battle. A five-headed beast labelled Salla, Zid, Noon, Amazon and Trendyol roars, each head showing a different stock count for the same product. '
        'The heads argue, sold out, no, eight, and attack. Close-up of the hero\'s eyes: enough. Secret technique: single source of truth! '
        'Three cuts of a giant pen, and all five tags show the same number. Sync!')

if __name__ == '__main__':
    p = Page(1000, 520, DESC, T, .5)
    scene(p, 1000, 520, (-8, 46, 1), (664, 112, 78), (972, 34), (972, 458),
          dict(roar=(720, 224), clang=(796, 104), b1=(676, 168, 92), t1=(552, 112), b2=(600, 270, 72), t2=(468, 330), b3=(560, 300, 66), t3=(466, 334)))
    p.save('../beast.svg')
    p = Page(620, 910, DESC, T, .5)
    scene(p, 620, 910, (-392, 442, 1), (160, 676, 84), (592, 826), (592, 848),
          dict(sold='SOLD\nOUT!', roar=(236, 640), clang=(196, 640), b1=(536, 316, 50), t1=(540, 252), b2=(526, 424, 68), t2=(450, 356), b3=(534, 292, 64), t3=(464, 336)))
    p.save('../beast-small.svg')
