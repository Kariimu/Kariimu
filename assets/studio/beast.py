"""The battle: one product, five channels, five different stock counts. Then one stroke of the pen."""
from cover import caption
from hero import *

T = 13
HIT = 4.2
HEADS = [('SALLA', '3', 105, 92), ('ZID', '12', 285, 74), ('NOON', '0', 468, 96), ('AMAZON', '27', 200, 340), ('TRENDYOL', '8', 388, 336)]


def fighter():
    """Mid-lunge towards the left. Mostly silhouette, the way a fast frame is drawn."""
    limbs = [([(776, 224), (800, 262), (826, 306)], 58, 'flat'), ([(822, 300), (764, 322), (742, 356), (706, 402)], 34, 'flat'), ([(824, 304), (878, 332), (930, 330), (968, 352)], 32, 'flat'),
             ([(706, 398), (684, 404)], 24, 'flat'), ([(966, 348), (984, 366)], 22, 'flat'), ([(784, 230), (744, 262), (704, 252)], 25, 'flat'), ([(790, 236), (770, 282), (716, 272)], 23, 'flat')]
    d = ''.join(stroke(*l) for l in limbs)
    coat = spikes([(800, 214), (870, 226), (980, 196), (930, 246), (1004, 262), (932, 284), (984, 316), (900, 306), (860, 340), (800, 300)], .1)
    hair = [(794, 160, 31), (764, 160, 14), (768, 144, 16), (784, 130, 17), (804, 127, 17), (823, 138, 17), (833, 156, 16), (832, 176, 14), (820, 192, 12), (752, 168, 9)]
    pen = g(PEN, at='translate(600 402) rotate(12) scale(1.62)')
    head = shape('M744 172C740 196 744 216 760 222C782 226 800 214 804 196L800 160z', PAPER, 3.5) + ink(([(744, 188), (756, 184), (766, 190)], 5, 'both'), ([(744, 178), (756, 174), (768, 182)], 4, 'both'))
    scarf = shape('M764 214Q790 232 812 208L820 224Q792 250 766 232z', SPOT, 3.5)
    return (shape(coat, INK, 5, PAPER) + pen + shape(d, INK, 6, PAPER) + shape(d, INK)
            + ink(([(812, 232), (862, 244), (940, 224)], 3, 'both'), ([(822, 262), (880, 270), (958, 264)], 3, 'both'), ([(786, 250), (804, 284), (818, 300)], 2.6, 'both'), ([(770, 326), (752, 350), (730, 382)], 2.6, 'both'), fill=PAPER)
            + head + shape('M746 203Q756 197 770 202L784 190H804Q802 214 786 220Q770 226 758 222Q748 216 746 203z', INK) + ink(([(752, 211), (764, 208)], 3.5, 'both'), fill=PAPER)
            + curls(hair, edge=3, seed=2, marks=1)
            + shape('M786 184Q804 180 806 198Q804 214 788 212z', SPOT, 3.5) + ink(([(794, 184), (792, 156), (772, 140)], 6, 'flat'), fill=SPOT) + scarf
            + circ(705, 254, 15, PAPER, 3.5) + circ(715, 272, 14, PAPER, 3.5))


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
    man = g(trail + g(g(fighter(), at=f'translate({hx} {hy}) scale({hk})'), air), dash)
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
    scene(p, 1000, 520, (-8, 40, 1), (800, 128, 100), (972, 34), (972, 458))
    p.save('../beast.svg')
    p = Page(620, 860, DESC, T, .8)
    scene(p, 620, 860, (-392, 384, 1), (166, 622, 88), (592, 500), (592, 798))
    p.save('../beast-small.svg')
