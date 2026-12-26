"""The battle: one product, five channels, five different stock counts. Then one stroke of the pen."""
from cover import caption
from hero import *

T = 13
HIT = 4.2
HEADS = [('SALLA', '3', 105, 92), ('ZID', '12', 285, 74), ('NOON', '0', 468, 96), ('AMAZON', '27', 200, 340), ('TRENDYOL', '8', 388, 336)]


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
    face = g(g(halo + head(p, 'dev', 'keen'), at='translate(-625 -425)'), at='translate(784 146) rotate(-7) scale(-.215 .215)')
    wave = p.loop(.8, [(0, 'transform:rotate(-3deg)'), (.5, 'transform:rotate(5deg) scaleX(1.06)'), (1, 'transform:rotate(-3deg)')], (812, 220))
    scarf = (g(shape('M806 214Q850 196 884 212T952 196Q960 208 950 216Q918 236 878 230T808 238z', SPOT, 4) + ink(([(830, 218), (870, 220), (920, 212)], 3, 'both')), wave)
             + shape('M756 212Q788 236 822 208L828 226Q796 254 760 234z', SPOT, 4) + ink(([(768, 228), (794, 238), (816, 226)], 3, 'both')))
    return (g(shape(coat, INK, 5, PAPER) + ink(([(830, 238), (880, 246), (950, 224)], 3, 'both'), ([(830, 266), (890, 272), (970, 264)], 3, 'both'), fill=PAPER), flap) + feet + pen + shape(d, INK, 6, PAPER) + shape(d, INK)
            + ink(([(786, 250), (804, 284), (818, 300)], 2.6, 'both'), ([(770, 326), (752, 350), (730, 378)], 2.6, 'both'), ([(850, 322), (890, 336), (930, 334)], 2.6, 'both'), ([(756, 262), (776, 262), (790, 252)], 2.6, 'both'), fill=PAPER)
            + cuff + g(fist, at='translate(706 256) rotate(-30)') + g(fist, at='translate(718 278) rotate(-30)') + face + scarf)


def monster(p, i, name, num, x, y, t):
    """One head on a long neck, with a price tag that lies until the hit."""
    before, after = p.appear(0, t), p.appear(t)
    neck = [(x - 200 + i * 12, 980), (x - 170, y + 300), (x - 140, y + 210 - (i % 2) * 30), (x - 96, y + 118), (x - 74, y + 40), (x - 28, y + 6)]
    nk = shape(stroke(neck, 62, 'flat'), INK, 4, PAPER) + ink(*[([(neck[3][0] - 26 + k * 8, neck[3][1] + 36 - k * 34), (neck[3][0] - 2 + k * 8, neck[3][1] + 28 - k * 34)], 4, 'both') for k in range(4)], fill=PAPER)
    mad = shape('M2-24L34-12L10-6z', SPOT) + ink(([(16, -20), (18, -8)], 4, 'both')) + ink(([(-4, -30), (18, -24), (40, -12)], 5, 'both'), fill=PAPER)
    calm = ink(([(0, -10), (14, -22), (30, -10)], 6, 'both'), fill=SPOT)
    skull = (shape('M-26-28L-92-66L-46-6zM-4-36L-48-90L14-36z', INK, 4, PAPER) + shape('M-34 22L-6 22L14 16L56 22C60 32 50 42 34 42C6 46-22 48-34 22z', INK, 4, PAPER)
             + shape('M-54 14C-60-26-22-48 8-38C32-32 54-24 70-12C76-4 74 6 64 8L14 10L-6 22L-30 36z', INK, 4, PAPER)
             + shape('M62 7L56 20L50 8zM46 9L40 21L34 9zM30 10L24 22L18 10zM48 22L43 12L38 22z', PAPER) + circ(60, -9, 3, PAPER))
    w = 108
    tag = lambda v, c: (g(rect(-w / 2, 0, w, 82, INK, r=4), at='translate(6 7)') + rect(-w / 2, 0, w, 82, c, 4, 4) + rect(-w / 2, 0, w, 27, INK, r=3)
                        + text(name, 0, 21, 20, 'hit', fill=PAPER, track=1) + text(v, 0, 73, 46, 'hit', slant=.08))
    swing = p.loop(1.9 + i * .17, [(0, 'transform:rotate(-5deg)'), (.5, 'transform:rotate(5deg)'), (1, 'transform:rotate(-5deg)')], (0, 0))
    signs = g(g(ink(([(0, -44), (0, 4)], 3.5, 'flat')) + g(tag(num, PAPER), before) + g(g(tag('12', SPOT), p.pop(t, (0, 40))), after), swing), at='translate(30 74)')
    sway = p.loop(3.1 + i * .37, [(0, 'transform:translate(0,0) rotate(0deg)'), (.5, f'transform:translate({6 - i * 2}px,-9px) rotate(-3deg)'), (1, 'transform:translate(0,0) rotate(0deg)')], (x - 60, y + 120))
    return g(nk, sway), g(g(skull + g(mad, before) + g(calm, after) + signs, at=f'translate({x} {y})'), sway)


def scene(p, W, H, hero_at, sync_at, cap1, cap2):
    pts = [(14, 14), (W - 14, 14), (W - 14, H - 14), (14, H - 14)]
    hx, hy, hk = hero_at
    bg = shape(poly(pts), PAPER) + rect(0, 0, W, H, 'url(#t1)') + p.boil([focus(330, 260, 330, 1100, 100, s, .02, .8) for s in (41, 42, 43)], .42)
    parts = [monster(p, i, *HEADS[i], HIT + .12 + abs(i % 3 - 2) * .14) for i in range(5)]
    beasts = ''.join(a for a, _ in parts) + ''.join(b for _, b in parts)  # every neck behind every head
    s = 'transform:translate({}px,{}px)'.format
    dash = p.track([(0, s(215, -14)), (HIT - .7, s(215, -14)), (HIT - .3, s(236, -22)), (HIT - .05, s(-14, 4)), (HIT + .2, s(0, 0)), (p.T, s(0, 0))])
    air = p.loop(2.6, [(0, s(0, 0)), (.5, s(0, -7)), (1, s(0, 0))])
    trail = g(rush(hx + 620 * hk, hy + 150 * hk, 520 * hk, 260 * hk, 14, 6, 0, INK, 12), p.appear(HIT - .3))
    man = g(trail + g(g(fighter(p), at=f'translate({hx} {hy}) scale({hk})'), air), dash)
    arc = shape('M720 20C420 40 210 200 60 470C260 300 470 170 740 120z', SPOT, 7)
    o = 'opacity:{};transform:scale({})'.format
    cut = g(arc, p.track([(0, o(0, .4)), (HIT - .06, o(0, .4)), (HIT - .05, o(1, .5)), (HIT + .1, o(1, 1)), (HIT + .3, o(1, 1.04)), (HIT + .5, o(0, 1.1)), (p.T, o(0, 1))], rest='opacity:0', origin=(740, 60)))
    flash = g(rect(0, 0, W, H, PAPER), p.track([(0, 'opacity:0'), (HIT, 'opacity:0'), (HIT + .02, 'opacity:.95'), (HIT + .22, 'opacity:0'), (p.T, 'opacity:0')]))
    sx, sy, sz = sync_at
    sync = g(g(text('SYNC!', sx, sy, sz, 'hit', fill=SPOT, slant=.16, edge=20, edgec=INK, track=3), at=f'rotate(-7 {sx} {sy})'), p.slam(HIT + .35, (sx, sy - 30), 2.6, 12))
    c1 = g(caption('ONE PRODUCT.\nFIVE STOCK COUNTS.', *cap1, 25, PAPER, INK, 12, 'end'), p.track([(0, 'opacity:0'), (.5, 'opacity:0'), (.52, 'opacity:1'), (HIT - .1, 'opacity:1'), (HIT, 'opacity:0'), (p.T, 'opacity:0')]))
    c2 = g(caption('ONE NUMBER, EVERYWHERE.', *cap2, 25, SPOT, INK, 12, 'end'), p.appear(HIT + 1))
    shake = p.track([(0, s(0, 0)), (HIT, s(0, 0)), (HIT + .05, s(-9, 6)), (HIT + .1, s(8, -7)), (HIT + .16, s(-6, -4)), (HIT + .22, s(5, 4)), (HIT + .3, s(0, 0)), (p.T, s(0, 0))])
    p.add(rect(1, 1, W - 2, H - 2, PAPER, 0, 10), p.panel(pts, g(bg + beasts + man + cut + sync, shake) + flash + c1 + c2))


DESC = ('A manga battle. A five-headed beast labelled Salla, Zid, Noon, Amazon and Trendyol, each head carrying a different stock count for the same product. '
        'The hero cuts across with a giant pen, and all five tags show the same number. Sync!')

if __name__ == '__main__':
    p = Page(1000, 520, DESC, T, .8)
    scene(p, 1000, 520, (-8, 46, 1), (664, 112, 78), (972, 34), (972, 458))
    p.save('../beast.svg')
    p = Page(620, 910, DESC, T, .8)
    scene(p, 620, 910, (-392, 442, 1), (160, 676, 84), (592, 530), (592, 848))
    p.save('../beast-small.svg')
