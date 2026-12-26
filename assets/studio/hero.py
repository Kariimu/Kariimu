"""The hero: Karim, in three-quarter view. 'pm' wears the suit, 'dev' wears headphones and a hoodie.

Everything here is drawn in portrait units (a 1250-unit square); bust() brings it down to page size."""
from ink import *

K = .47                      # portrait units to page units
CX, CY = 625, 425            # what lands on the origin of bust()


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


def share(p, key, draw):
    """Ink a part once per page and reuse it, so three portraits cost little more than one."""
    if not any(d.startswith(f'<g id="{key}"') for d in p.defs):
        if key == 'hair':                                     # portrait tones: coarser, because portraits are scaled down
            for i, (gap, rad) in enumerate([(12.5, 2.3), (11.5, 3.2), (10, 3.9)], 1):
                p.defs.append(f'<pattern id="h{i}" width="{gap}" height="{gap}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="{gap / 2}" cy="{gap / 2}" r="{rad}" fill="{INK}"/></pattern>')
        p.defs.append(f'<g id="{key}">{draw()}</g>')
    return f'<use href="#{key}"/>'


def blob(pts, per=6):
    """A closed, smooth outline."""
    return poly(curve(pts, per, True))


def inside(x, y, pts):
    hit = False
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            hit = not hit
    return hit


# ---------- hair ----------
RIM = [(457, 628), (418, 585), (392, 520), (374, 450), (370, 370), (380, 300), (394, 240), (430, 198), (480, 172), (530, 150), (580, 136), (630, 128),
       (690, 132), (748, 146), (795, 168), (832, 196), (860, 236), (874, 284), (860, 326)]
EDGE = [(846, 318), (828, 292), (800, 286), (768, 268), (730, 262), (694, 282), (664, 284), (640, 258), (600, 258), (556, 268), (572, 300), (584, 330),
        (566, 360), (546, 390), (536, 432), (528, 470), (508, 470), (500, 438), (450, 405), (420, 440), (418, 500), (440, 548), (462, 580)]


def coil(x, y, r, a, turns=1.25, w=4):
    """One curl: a spiral drawn with a single stroke of the pen."""
    m = 11
    return [(x + math.cos(a + i / m * turns * math.tau) * r * (1 - .62 * i / m), y + math.sin(a + i / m * turns * math.tau) * r * (1 - .62 * i / m) * .9) for i in range(m + 1)], w, 'both', 3


def scatter(area, gap, seed, box):
    """Evenly spaced points inside an outline."""
    rnd, out = random.Random(seed), []
    for _ in range(9000):
        x, y = rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3])
        if inside(x, y, area) and all((x - a) ** 2 + (y - b) ** 2 > gap * gap for a, b in out):
            out.append((x, y))
    return out


def hair():
    rnd, area = random.Random(12), RIM + EDGE
    base = shape(blob(area, 4), INK)
    edge, tips = '', []
    line = curve(RIM, 4)
    for i in range(0, len(line), 2):                         # the silhouette is made of curls, not of a line
        x, y = line[i]
        r = rnd.uniform(15, 23)
        edge += circ(x + rnd.uniform(-4, 4), y + rnd.uniform(-4, 4), r, INK)
        dx, dy = x - 620, y - 360
        l = math.hypot(dx, dy)
        if i % 4 == 0:
            tips.append(coil(x + dx / l * r * .75, y + dy / l * r * .75, rnd.uniform(11, 17), rnd.uniform(0, 6.3), 1.05, 6))
    front = [(838, 316, 13), (820, 300, 15), (796, 288, 16), (770, 276, 15), (742, 266, 15), (716, 266, 15), (690, 276, 17), (668, 272, 15), (640, 258, 15), (612, 256, 14), (582, 260, 13)]
    edge += ''.join(circ(x, y, r, INK) for x, y, r in front)
    tips += [coil(x, y + r * .7, r * .72, rnd.uniform(0, 6.3), 1.05, 5.5) for x, y, r in front[1:-1:2]]
    lit, dim = [], []
    big = scatter(area, 46, 4, (365, 120, 880, 620))
    small = [q for q in scatter(area, 21, 7, (365, 120, 880, 620)) if all((q[0] - a) ** 2 + (q[1] - b) ** 2 > 900 for a, b in big)]
    for pts, lo, hi, wide in ((big, 17, 25, 6.4), (small, 7, 12, 4)):
        for x, y in pts:
            light = (x - 470) / 420 + (300 - y) / 380 + rnd.uniform(-.22, .22)     # lamp above and in front
            turn = math.atan2(y - 360, x - 600) + rnd.uniform(-.9, .9)             # curls open away from the scalp
            c = coil(x, y, rnd.uniform(lo, hi), turn, rnd.uniform(.9, 1.5) if hi > 20 else rnd.uniform(.5, .85), wide * rnd.uniform(.8, 1.15))
            (lit if light > .62 else dim).append(c)
    temple = [([(558 + k * 2, 290 + k * 11), (574 + k * 1.4 - max(0, k - 4) * 9, 296 + k * 11), (592 - max(0, k - 3) * 11, 306 + k * 11)], 5, 'out') for k in range(9)]
    burn = [([(530, 440 + k * 9), (536, 448 + k * 9), (540 - k * .5, 460 + k * 9)], 4, 'out') for k in range(6)]
    return base + edge + ink(*tips) + ink(*temple, *burn) + ink(*dim, fill='#5c5c5c') + ink(*lit, fill=PAPER)


# ---------- face ----------
SKIN = [(520, 300), (600, 200), (720, 180), (820, 240), (842, 300), (849, 350), (851, 396), (857, 424), (849, 458), (846, 490), (855, 530), (856, 556), (846, 592), (838, 632),
        (818, 678), (790, 716), (744, 745), (692, 752), (632, 736), (572, 706), (524, 664), (506, 612), (496, 555), (490, 450)]
EAR = [(500, 446), (482, 420), (452, 407), (426, 419), (414, 458), (419, 505), (436, 541), (460, 564), (484, 568), (499, 552)]


def ear():
    return (shape(blob(EAR), PAPER, 8) + ink(([(486, 440), (456, 426), (436, 446), (434, 488), (446, 520)], 6.5, 'both'), ([(484, 468), (464, 462), (454, 484), (470, 504), (484, 512)], 6, 'both'), ([(492, 484), (482, 500), (488, 520)], 5, 'both'))
            + shape(blob([(478, 470), (460, 474), (458, 496), (474, 502)]), 'url(#h3)'))


def beard():
    """Solid along the jaw, thinning out hair by hair towards the cheek."""
    rnd = random.Random(21)
    top = [(504, 520), (512, 572), (532, 616), (566, 650), (612, 678), (662, 698), (712, 710), (756, 706), (788, 688), (810, 656), (824, 622), (839, 602)]
    low = [(838, 634), (818, 680), (790, 718), (744, 748), (692, 756), (632, 740), (572, 710), (522, 667), (503, 612), (499, 556), (502, 500)]
    hairs, line = [], curve(top, 7)
    for i, (x, y) in enumerate(line):
        t = i / len(line)
        a = math.radians(118 - 66 * t if t < .8 else 120)     # growth turns from down the cheek to along the chin
        for _ in range(2):
            l, dx = rnd.uniform(18, 46), rnd.uniform(-6, 6)
            ex, ey = x + dx - math.cos(a) * l * .35 + (6 if t < .7 else 0), y - math.sin(a) * l * .75
            hairs.append(([(x + dx, y + 7), ((x + dx + ex) / 2 + 3, (y + ey) / 2), (ex, ey)], rnd.uniform(4.6, 7.2), 'out', 3))
    fade = [(508, 462), (534, 470), (552, 516), (580, 556), (622, 594), (656, 636), (704, 676), (740, 692), (690, 700), (620, 680), (560, 640), (522, 590), (506, 530)]
    stray = []
    for x, y in scatter(fade, 12.5, 9, (505, 460, 745, 702)):
        stray.append(([(x, y), (x + 3, y + 8), (x + 2 + rnd.uniform(-2, 5), y + rnd.uniform(13, 19))], rnd.uniform(2.6, 4), 'both', 3))
    shine = [([(560 + k * 26, 690 + k * 10 - k * k * .8), (574 + k * 26, 700 + k * 9 - k * k * .8), (590 + k * 25, 706 + k * 8 - k * k * .8)], 3.4, 'both', 3) for k in range(8)]
    shine += [([(514 + k * 8, 610 + k * 18), (520 + k * 9, 624 + k * 18), (530 + k * 10, 634 + k * 18)], 3, 'both', 3) for k in range(4)]
    return (shape(blob(fade), 'url(#h2)') + shape(poly(curve(top, 5) + curve(low, 5)), INK) + ink(*hairs, *stray) + ink(*shine, fill='#7a7a7a')
            + shape(blob([(734, 646), (752, 641), (772, 646), (766, 664), (752, 676), (740, 664)]), INK) + ink(*[([(738 + k * 7, 640), (740 + k * 6, 654), (745 + k * 4, 674)], 5, 'both', 3) for k in range(5)]))


def moustache(dy=0):
    top = [(640, 584), (636, 566), (654, 551), (694, 545), (734, 550), (760, 561), (788, 560), (812, 576), (822, 602), (818, 626)]
    low = [(806, 612), (796, 590), (774, 581), (752, 578), (716, 570), (686, 568), (662, 574)]
    rnd, hairs = random.Random(3), []
    for i, (x, y) in enumerate(curve(top[1:9], 5)):
        s = -1 if x < 758 else 1
        hairs.append(([(x, y - 5), (x + s * 5, y + 6), (x + s * 11, y + 17)], rnd.uniform(5, 7), 'both', 3))
    hairs += [([(817, 606), (824, 624), (822, 646)], 8, 'both'), ([(810, 612), (815, 630), (812, 644)], 5, 'both'), ([(640, 576), (634, 588), (636, 600)], 5, 'both')]
    return g(shape(poly(curve(top, 5) + curve(low, 5)), INK) + ink(*hairs) + ink(*[([(664 + k * 17, 556 + k * k * .5), (672 + k * 17, 562 + k * k * .5), (678 + k * 17, 568 + k * k * .3)], 2.6, 'both', 3) for k in range(7)], fill='#7a7a7a'), at=f'translate(0 {dy})' if dy else None)


def nose():
    shade = [(800, 478), (814, 520), (814, 540), (802, 552), (818, 572), (830, 596), (844, 594), (855, 556), (855, 528), (846, 490), (836, 474)]
    return (shape(blob(shade), 'url(#h2)') + ink(([(781, 440), (790, 466), (802, 498), (812, 526), (813, 541), (802, 552), (786, 554)], 8.5, 'both'), ([(786, 424), (780, 434), (781, 448)], 5, 'both'),
            ([(714, 506), (703, 520), (708, 535), (726, 542)], 6.5, 'both'), ([(730, 540), (752, 537), (768, 544), (778, 555)], 9, 'both'), ([(806, 552), (802, 558), (796, 560)], 4, 'both'))
            + ink(([(770, 520), (786, 516), (796, 522)], 3, 'both')))


def eye_near(p, look):
    lid = [(622, 436), (640, 418), (666, 407), (692, 408), (710, 422), (722, 446)]
    white = poly(curve(lid, 5) + curve([(722, 446), (702, 454), (672, 455), (644, 446), (622, 436)], 5))
    iris = (circ(686, 430, 20, INK, ry=23) + circ(688, 440, 13, '#777', ry=9) + circ(686, 430, 9, INK, ry=11) + circ(677, 420, 8, PAPER, ry=8.5) + circ(696, 441, 3.6, PAPER))
    op = (shape(white, PAPER) + g(shape(poly([(610, 400), (730, 400), (730, 419), (610, 428)]), 'url(#h2)') + g(iris, look), extra=p.clip(white))
          + ink((lid, 15, 'both'), ([(622, 436), (608, 434), (596, 440)], 6, 'out'), ([(630, 428), (614, 422), (606, 424)], 5, 'out'), ([(644, 447), (676, 457), (708, 453)], 5, 'both')))
    sh = ink(([(622, 434), (650, 448), (688, 452), (722, 444)], 12, 'both'), ([(640, 444), (630, 454)], 5, 'out'), ([(660, 450), (654, 461)], 5, 'out'), ([(684, 452), (684, 463)], 5, 'out'))
    fold = ink(([(634, 410), (664, 395), (696, 396), (716, 410)], 5, 'both'), ([(646, 468), (680, 474), (712, 466)], 4, 'both'), ([(606, 448), (592, 454), (582, 464)], 4, 'both'))
    return op, sh, fold


def eye_far(p, look):
    lid = [(786, 458), (796, 440), (814, 429), (834, 432), (849, 452)]
    white = poly(curve(lid, 5) + curve([(849, 452), (840, 468), (820, 474), (800, 468), (786, 458)], 5))
    iris = (circ(821, 452, 15.5, INK, ry=20) + circ(822, 461, 10, '#777', ry=8) + circ(821, 452, 7, INK, ry=10) + circ(814, 443, 6, PAPER, ry=7) + circ(829, 462, 3, PAPER))
    op = (shape(white, PAPER) + g(shape(poly([(780, 422), (856, 422), (856, 442), (780, 448)]), 'url(#h2)') + g(iris, look), extra=p.clip(white))
          + ink((lid, 14, 'both'), ([(847, 448), (857, 450), (864, 446)], 6, 'out'), ([(800, 469), (822, 476), (841, 468)], 4.5, 'both')))
    sh = ink(([(786, 456), (806, 470), (830, 472), (850, 458)], 11, 'both'), ([(836, 470), (840, 480)], 5, 'out'), ([(818, 472), (818, 482)], 5, 'out'))
    fold = ink(([(794, 426), (814, 417), (836, 419), (848, 430)], 4.5, 'both'), ([(804, 484), (824, 488), (842, 482)], 3.6, 'both'))
    return op, sh, fold


def brow(top, low, seed, lean):
    rnd, hairs = random.Random(seed), []
    for x, y in curve(top, 5)[1:-1]:
        hairs.append(([(x - lean * 2, y + 12), (x + lean * 4, y + 2), (x + lean * 11, y - 5)], rnd.uniform(4, 6.5), 'out', 3))
    return shape(poly(curve(top, 5) + curve(low, 5)), INK) + ink(*hairs)


def brows(p, mood):
    a = brow([(602, 400), (630, 378), (668, 364), (708, 370), (748, 392)], [(750, 408), (738, 411), (704, 394), (664, 387), (630, 394), (602, 402)], 5, -1)
    b = brow([(794, 398), (816, 386), (842, 392), (860, 416)], [(860, 428), (838, 412), (814, 407), (796, 414)], 6, 1)
    if mood == 'doubt':                                       # one eyebrow goes up
        up = p.loop(5, [(0, 'transform:translate(0,0)'), (.3, 'transform:translate(0,0)'), (.36, 'transform:translate(-2px,-22px) rotate(-3deg)'), (.8, 'transform:translate(-2px,-22px) rotate(-3deg)'), (.86, 'transform:translate(0,0)'), (1, 'transform:translate(0,0)')], (680, 390), rest='transform:translate(-2px,-22px) rotate(-3deg)')
        return g(g(a, up), at='translate(0 4)') + g(b, at='translate(-2 8)')
    if mood == 'fierce':
        return g(a, at='rotate(11 690 392) translate(4 12)') + g(b, at='rotate(-13 806 404) translate(-4 16)')
    if mood == 'keen':
        return g(a, at='rotate(5 680 390) translate(2 2)') + g(b, at='rotate(-4 830 400) translate(-2 6)')
    return a + b


CHEEK = ink(([(700, 512), (676, 536), (650, 550)], 5, 'both'), ([(622, 556), (626, 574), (622, 590)], 4.5, 'both'), ([(822, 548), (832, 566), (832, 584)], 4, 'both'))
BLUSH = ink(*[([(608 + k * 15, 506), (600 + k * 15, 520)], 4, 'both') for k in range(4)])


def mouth(kind):
    if kind == 'flat':
        return ink(([(676, 602), (716, 604), (756, 612), (796, 606)], 9, 'both'), ([(724, 628), (750, 633), (772, 630)], 5, 'both'), ([(672, 596), (666, 604)], 5, 'both'))
    if kind == 'grin':
        o = poly(curve([(652, 574), (700, 582), (752, 594), (806, 596)], 6) + curve([(806, 596), (800, 630), (772, 660), (734, 660), (692, 630), (652, 574)], 6))
        teeth = poly(curve([(656, 576), (700, 583), (752, 595), (804, 597)], 6) + curve([(803, 608), (782, 622), (742, 619), (694, 604), (656, 576)], 6))
        tongue = blob([(712, 640), (742, 630), (776, 638), (770, 656), (736, 657)])
        gaps = [([(x, y), (x + 1, y + h)], 2.4, 'flat', 2) for x, y, h in ((688, 582, 18), (708, 585, 24), (730, 590, 25), (754, 595, 26), (776, 597, 24), (792, 597, 17))]
        return shape(o, INK, 7) + shape(tongue, '#8a8a8a') + shape(teeth, PAPER) + ink(*gaps, fill='#999') + CHEEK
    o = poly(curve([(654, 576), (700, 583), (752, 595), (808, 598)], 6) + curve([(808, 598), (792, 622), (764, 634), (728, 629), (688, 608), (654, 576)], 6))
    gaps = [([(x, y), (x + 1, y + h)], 2.2, 'flat', 2) for x, y, h in ((690, 584, 20), (710, 588, 28), (732, 592, 34), (756, 597, 34), (778, 598, 27))]
    return shape(o, PAPER, 7.5) + ink(*gaps, fill='#aaa') + shape(poly([(792, 598), (808, 598), (794, 618), (786, 624)]), INK) + ink(([(722, 640), (750, 645), (774, 640)], 4.5, 'both')) + CHEEK


# ---------- clothes ----------
def neck():
    s = [(462, 560), (458, 640), (452, 720), (470, 800), (590, 890), (700, 850), (728, 780), (730, 735), (640, 730), (540, 670)]
    under = [(506, 612), (524, 664), (572, 706), (632, 737), (692, 753), (732, 748), (730, 790), (690, 812), (610, 800), (540, 740), (500, 670)]
    return shape(poly(s), PAPER, 7) + shape(blob(under), 'url(#h3)') + ink(([(520, 700), (556, 780), (590, 860)], 6, 'both'), ([(690, 800), (660, 850), (622, 880)], 5, 'both'), ([(470, 600), (466, 660), (470, 700)], 4, 'both'))


def suit():
    coat = 'M440 714Q400 782 340 808L120 876Q60 900 40 980L-10 1330H1240L1190 1010Q1172 930 1090 902L870 834Q790 800 730 752L600 1010z'
    left = 'M442 712Q340 830 298 904L342 932L276 966Q290 1070 350 1170L520 1330H600L486 960z'
    right = 'M730 752Q820 830 886 910L850 936L918 970Q916 1080 876 1180L800 1330H640L700 960z'
    folds = ink(([(150, 960), (190, 1080), (180, 1230)], 8, 'both'), ([(1080, 980), (1040, 1090), (1056, 1230)], 8, 'both'), ([(230, 900), (250, 960), (244, 1010)], 5, 'both'), ([(1000, 916), (980, 970), (986, 1010)], 5, 'both'))
    return (neck() + shape(coat, PAPER, 9) + shape(coat, 'url(#h2)') + folds + shape('M440 716L470 960L540 1330H740L732 960L728 760L610 900z', PAPER)
            + ''.join(shape(d, PAPER, 8) + shape(d, 'url(#h1)') for d in (left, right)) + ink(([(842, 988), (878, 1002)], 7, 'flat'))
            + shape('M566 984L536 1330H672L620 984z', INK) + shape('M534 908L604 900L662 908L622 986H566z', INK, 5, PAPER) + ink(*[([(552 - k * 2, 1070 + k * 50), (600, 1046 + k * 50), (634 + k * 3, 1036 + k * 50)], 5, 'both') for k in range(5)], fill='#6d6d6d')
            + shape('M432 712Q440 700 456 712L596 892L484 962Q440 850 432 712z', PAPER, 8) + shape('M736 760L614 892L712 966Q740 880 736 760z', PAPER, 8) + shape('M596 892L484 962L478 930z', 'url(#h1)'))


def hoodie():
    top = 'M436 708Q380 790 300 824L120 880Q50 910 30 1000L-20 1330H1240L1190 1020Q1170 930 1080 896L880 830Q800 800 742 744L600 980z'
    hood = 'M446 676Q372 716 384 800Q420 930 590 990Q720 950 772 850Q796 780 738 732Q720 840 604 896Q480 840 446 676z'
    return (neck() + shape(top, INK, 9) + ink(([(150, 960), (196, 1080), (180, 1240)], 9, 'both'), ([(1076, 980), (1036, 1090), (1056, 1240)], 9, 'both'), ([(300, 850), (330, 930), (320, 1000)], 6, 'both'), ([(900, 860), (880, 930), (890, 990)], 6, 'both'), fill=PAPER)
            + shape(hood, INK, 10, PAPER) + ink(([(410, 770), (470, 880), (580, 950)], 5, 'both'), ([(750, 800), (700, 890), (610, 950)], 5, 'both'), ([(436, 740), (490, 840), (570, 904)], 4, 'both'), fill=PAPER)
            + ink(([(528, 966), (516, 1050), (530, 1130)], 13, 'flat'), ([(652, 966), (672, 1046), (662, 1110)], 13, 'flat'), fill=PAPER) + rect(518, 1126, 24, 34, SPOT, 5, 5) + rect(650, 1106, 24, 34, SPOT, 5, 5))


def headphones(p):
    outer = [(434, 440), (424, 330), (456, 220), (530, 140), (630, 104), (716, 122)]
    inner = [(710, 156), (636, 146), (560, 180), (500, 250), (474, 338), (482, 440)]
    band = shape(poly(curve(outer, 6) + curve(inner, 6)), SPOT, 9)
    gloss = ink(([(440, 330), (468, 232), (534, 158)], 7, 'both'), ([(560, 142), (596, 126), (630, 118)], 7, 'both'), fill=PAPER)
    cup = (shape(blob([(500, 412), (522, 470), (516, 548), (486, 584), (470, 560), (468, 440)]), INK, 8) + circ(448, 494, 60, SPOT, 9, 86) + circ(442, 494, 42, PAPER, 6, 64) + circ(442, 494, 42, 'url(#h2)', 0, 64)
           + circ(438, 494, 22, INK, 0, 35) + ink(([(404, 470), (408, 436), (428, 416)], 7, 'both'), ([(498, 470), (500, 510), (488, 546)], 5, 'both')) + ink(([(428, 482), (432, 470), (440, 466)], 5, 'both'), fill=PAPER))
    return band + gloss + rect(444, 398, 24, 40, INK, r=4) + cup


# ---------- putting him together ----------
def head(p, mode='pm', mood='smile', delay=0):
    look = p.loop(6.4, [(0, 'transform:translateX(0)'), (.44, 'transform:translateX(0)'), (.47, 'transform:translateX(-13px)'), (.66, 'transform:translateX(-13px)'), (.69, 'transform:translateX(0)'), (1, 'transform:translateX(0)')], delay=delay)
    (a, a2, f1), (b, b2, f2) = eye_near(p, look), eye_far(p, look)
    st = lambda *v: [(0, f'opacity:{v[0]}'), (.9, f'opacity:{v[1]}'), (.932, f'opacity:{v[0]}'), (.955, f'opacity:{v[1]}'), (.985, f'opacity:{v[0]}'), (1, f'opacity:{v[0]}')]
    op, sh = p.loop(6.4, st(1, 0), ease='step-end', delay=delay), p.loop(6.4, st(0, 1), ease='step-end', delay=delay)
    skin = blob(SKIN)
    shadow = [(520, 270), (590, 250), (690, 262), (770, 262), (850, 310), (852, 346), (812, 316), (760, 296), (700, 312), (640, 288), (596, 296), (606, 340), (570, 380), (550, 440), (520, 470)]
    jaw = ink(([(842, 300), (849, 350), (851, 396), (857, 424), (849, 458), (846, 490), (855, 530), (856, 556), (846, 592)], 10, 'flat'), ([(840, 604), (832, 640), (818, 678)], 9, 'both'))
    hr = share(p, 'hair', hair)
    mouth_y = 6 if mood in ('doubt', 'fierce') else 0
    face = (shape(skin, PAPER) + g(shape(blob(shadow), 'url(#h1)'), extra=p.clip(skin)) + jaw + share(p, 'beard', beard) + share(p, 'nose', nose) + mouth({'doubt': 'flat', 'fierce': 'flat', 'keen': 'grin'}.get(mood, 'smile')) + (g(share(p, 'tache', moustache), at=f'translate(0 {mouth_y})') if mouth_y else share(p, 'tache', moustache))
            + BLUSH + f1 + f2 + g(a + b, op) + g(a2 + b2, sh) + brows(p, mood))
    return face + hr + (share(p, 'phones', lambda: headphones(p)) if mode == 'dev' else share(p, 'ear', ear))


def bust(p, mode='pm', mood='smile', delay=0, flip=False):
    nod = p.loop(5.2, [(0, 'transform:translateY(0) rotate(0deg)'), (.5, 'transform:translateY(7px) rotate(1.1deg)'), (1, 'transform:translateY(0) rotate(0deg)')], (560, 740), delay=delay)
    top = g(head(p, mode, mood, delay), nod)
    s = share(p, mode, suit if mode == 'pm' else hoodie) + top
    return g(s, at=f'scale({-K if flip else K} {K}) translate({-CX} {-CY})')


# the dip pen, nib at the origin
PEN = (shape('M0 0L9-34Q14-46 24-50L36-38Q34-26 22-20z', PAPER, 3) + ink(([(2, -3), (16, -24), (20, -31)], 2.2, 'flat')) + circ(20, -31, 3.2, INK)
       + shape('M22-52L38-36L128-138Q136-152 128-160Q118-168 106-158z', SPOT, 4) + shape('M22-52L38-36L48-47L32-63z', INK) + ink(([(52, -76), (112, -146)], 4, 'both'), fill=PAPER))
