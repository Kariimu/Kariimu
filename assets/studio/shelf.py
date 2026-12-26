"""The skills, as collected volumes in four story arcs. Volume one is on the right, of course.
A mouse pointer opens the arcs. The cat on the shelf has opinions about mice."""
from cover import caption, sfx
from hero import *

VOLS = ['SALLA', 'ZID', 'REACT', 'JAVASCRIPT', 'HTML & CSS', 'RTL DESIGN', 'PYTHON', 'FASTAPI', 'FLASK', 'PHP',
        'POSTGRESQL', 'FIREBASE', 'TENSORFLOW', 'PYTORCH', 'YOLOV8', 'OPENCV', 'DOCKER', 'LINUX', 'GIT', 'POWER BI']
LOOK = [(SPOT, INK, 0), (INK, PAPER, 0), (PAPER, INK, 0), (PAPER, INK, 1), (INK, SPOT, 0), (PAPER, INK, 0), (SPOT, INK, 0), (PAPER, INK, 1), (INK, PAPER, 0), (PAPER, INK, 0)]
TALL = [0, -6, 14, 6, -4, 12, 6, 0, 8, 2, 8, -4, 14, 0, 8, 10, 6, 14, 0, 4]
T = 32
CLICK, ARCS, STALK, WAKE, LEAP, LAND, BACK, NEW = 3.4, (4, 7.8, 11.4, 14.8), 18.2, 19.4, 21, 21.7, 25.4, 27
STORY = [('STOREFRONT', 0, 6), ('BACK-END', 6, 12), ('A.I.', 12, 16), ('TOOLS', 16, 20)]


def volume(k, bw):
    """One spine, standing on the origin."""
    fill, col, tone = LOOK[k % 10]
    v, h = VOLS[k], 212 + TALL[k]
    s = rect(-bw / 2, -h, bw, h, PAPER, 9, stroke=PAPER) + rect(-bw / 2, -h, bw, h, fill, 4) + (rect(-bw / 2, -h, bw, h, 'url(#t1)') if tone else '')
    s += ink(([(-bw / 2 + 5, -h + 12), (bw / 2 - 5, -h + 12)], 3, 'flat'), ([(-bw / 2 + 5, -44), (bw / 2 - 5, -44)], 3, 'flat'), fill=col)
    if tone:
        s += rect(-bw / 2 + 4, -h + 18, bw - 8, h - 68, PAPER)
    size = min(28, 27 * (h - 74) / width(v, 27, 'hit', .8))
    s += g(text(v, 0, size * .37, size, 'hit', fill=col, track=.8), at=f'translate(0 {n(-h + 16 + (h - 64) / 2)}) rotate(90)')
    return s + circ(0, -23, 13, col) + text(str(k + 1), 0, -16.5, 18, 'hit', fill=fill)


def book(p, k, bw):
    return share(p, f'v{k}', lambda: volume(k, bw))


def shelf(p, spots, bw, lean, per):
    """The books on their boards. They get opened, knocked over and tidied up."""
    out, r = '', 'transform:translate({}px,{}px) rotate({}deg)'.format
    for k, (x, y) in enumerate(spots):
        i, stops = k % per, [(0, r(0, 0, 0))]
        if k == 0:                                            # volume one answers the click
            stops += [(CLICK, r(0, 0, 0)), (CLICK + .16, r(0, -46, 2)), (ARCS[0], r(0, -40, 2)), (ARCS[0] + .1, r(0, 0, 0))]
        a, b = LAND + .1 + i * .05 + (k // per) * .25, BACK + i * .05
        stops += [(a, r(0, 0, 0)), (a + .22, r(0, 0, -lean * 1.12)), (a + .34, r(0, 0, -lean * .9)), (a + .44, r(0, 0, -lean)), (b, r(0, 0, -lean)), (b + .16, r(0, 0, 2)), (b + .26, r(0, 0, 0)), (T, r(0, 0, 0))]
        out += g(g(book(p, k, bw), p.track(stops, origin=(-bw / 2, 0))), at=f'translate({n(x)} {y})')
    return out


def arc(p, W, H, i, bw):
    """A story arc: its volumes fly off the shelf and line up for the camera, right to left."""
    name, a, b = STORY[i]
    t, end = ARCS[i], (ARCS + (STALK,))[i + 1]
    big, m = W > 800, b - a
    bg, line, tone = [(SPOT, INK, ''), (INK, '#5a5a5a', ''), (PAPER, INK, 'url(#t1)'), (INK, SPOT, '')][i]
    fx, fy = (330, 250) if big else (W / 2, H * .68)
    out = rect(0, 0, W, H, bg) + (rect(0, 0, W, H, tone) if tone else '') + focus(fx, fy, 250 if big else 300, 1150, 74, 40 + i, .02, .8, line)
    k, step = (1.34, min(104, 560 / m)) if big else (1.52, 438 / m if m > 4 else 100)
    up = 'transform:translateY({}px)'.format
    for j in range(m):
        c = (m - 1) / 2 - j
        x, y, q = fx + c * step, (404 if big else H - 62) + abs(c) ** 2 * 3, t + .12 + j * .13
        fly = p.track([(0, up(H)), (q, up(H)), (q + .24, up(-26)), (q + .36, up(5)), (q + .46, up(0)), (end, up(-10)), (T, up(-10))])
        out += g(g(book(p, a + j, bw), at=f'translate({n(x)} {n(y)}) rotate({n(c * (3.2 if big else 1.6))}) scale({k})'), fly)
    cx, room = (824, 280) if big else (W / 2, 440)
    z = min(118 if big else 128, 100 * room / width(name, 100, 'hit', 1.5))
    strip = f'VOLUMES {a + 1} TO {b}'
    y0 = 92 if big else 66
    w = width(strip, 27, 'hit', 1)
    out += g(shape(poly([(cx - w / 2 - 14, y0 - 30), (cx + w / 2 + 22, y0 - 30), (cx + w / 2 + 14, y0 + 8), (cx - w / 2 - 22, y0 + 8)]), INK, 4, PAPER) + text(strip, cx, y0, 27, 'hit', fill=PAPER, slant=.12, track=1), p.slide(t + .1, 420, 0))
    y1 = y0 + 30 + z * .84
    out += sfx(p, name, cx, y1, z, t + .35, PAPER, -4) + sfx(p, 'ARC', cx, y1 + (128 if big else 122), 128 if big else 124, t + .7, SPOT, -4)
    return g(out, p.appear(t, end))


def cat(p, x, y, k=.72, dream=True):
    """Asleep. For now."""
    tail = p.loop(2.8, [(0, 'transform:rotate(-7deg)'), (.5, 'transform:rotate(16deg)'), (1, 'transform:rotate(-7deg)')], (96, -14))
    breath = p.loop(3.4, [(0, 'transform:scaleY(1)'), (.5, 'transform:scaleY(1.06)'), (1, 'transform:scaleY(1)')], (0, 0))
    ear = p.loop(4.1, [(0, 'transform:rotate(0deg)'), (.86, 'transform:rotate(0deg)'), (.9, 'transform:rotate(-16deg)'), (.94, 'transform:rotate(0deg)'), (1, 'transform:rotate(0deg)')], (-70, -52))
    z = ''
    for i in range(3 if dream else 0):
        c = p.loop(3.6, [(0, 'opacity:0;transform:translate(0,0) scale(.4)'), (.2, 'opacity:1;transform:translate(8px,-14px) scale(.7)'), (.8, 'opacity:1;transform:translate(30px,-52px) scale(1.15)'), (1, 'opacity:0;transform:translate(36px,-62px) scale(1.2)')], (-52, -76), 'linear', -1.2 * i, 'opacity:1;transform:translate(%dpx,%dpx) scale(%s)' % (11 * i, -20 * i, .6 + i * .25))
        z += g(text('Z', -52, -70, 30, 'hit', fill=INK, slant=.15, edge=7), c)
    body = shape('M-60 0C-64-52-10-78 40-70C92-62 112-34 108 0z', INK) + ink(([(30, -10), (58, -34), (86, -16)], 3, 'both'), fill=PAPER)
    head = shape('M-98 0C-112-20-104-46-78-50C-50-52-34-36-38-14Q-40 0-54 0z', INK, 3, PAPER) + g(shape('M-76-44L-62-70L-50-40z', INK, 3, PAPER), ear) + shape('M-100-34L-102-62L-80-46z', INK, 3, PAPER)
    face = ink(([(-94, -22), (-87, -17), (-80, -22)], 3, 'both'), ([(-66, -22), (-59, -17), (-52, -22)], 3, 'both'), fill=PAPER) + shape('M-77-14h7l-3.5 4z', SPOT)
    return g(g(ink(([(92, -10), (124, 4), (128, 40), (112, 62), (122, 82)], 15, 'out')), tail) + g(body, breath) + head + face + z, at=f'translate({x} {y}) scale({k})')


def awake(x, y, k=.72):
    """The same head, eyes open."""
    d = shape('M-98 0C-112-20-104-46-78-50C-50-52-34-36-38-14Q-40 0-54 0z', INK, 3, PAPER) + shape('M-76-44L-64-76L-50-40z', INK, 3, PAPER) + shape('M-100-34L-100-68L-80-46z', INK, 3, PAPER)
    d += ''.join(circ(q, -25, 9, SPOT, 0) + circ(q + 2, -25, 2.6, INK, 0, 7) for q in (-88, -59)) + shape('M-77-12h7l-3.5 4z', SPOT)
    return g(d, at=f'translate({x} {y}) scale({k})')


def leaping():
    """Every claw out, heading right."""
    limbs = [([(-58, 4), (-10, -12), (48, -6)], 25, 21), ([(-62, 8), (-98, 26), (-134, 14)], 15, 6), ([(-50, 14), (-80, 46), (-116, 44)], 14, 6),
             ([(52, 0), (92, 2), (128, -16)], 13, 7), ([(44, 8), (84, 22), (118, 12)], 12, 7), ([(-74, -4), (-112, -30), (-128, -70), (-160, -76)], 9, 4), ([(56, -14), (76, -30)], 18, 22)]
    ears = shape('M58-44L56-76L78-54zM80-54L96-78L100-46z', INK, 4, PAPER)
    claws = ink(*[([(x, y), (x + 12, y + d)], 3.5, 'out') for x, y in ((132, -18), (122, 10)) for d in (-7, 0, 6)], fill=INK)
    face = circ(74, -35, 6.5, SPOT) + circ(91, -36, 6.5, SPOT) + circ(76, -35, 2, INK, 0, 5) + circ(93, -36, 2, INK, 0, 5) + shape('M78-20Q88-10 98-22Q88-16 78-20z', PAPER)
    trail = ink(*[([(-150, d), (-250, d + 8), (-370, d + 34)], 9, 'out') for d in (-46, -8, 34)])
    return trail + claws + ears + solid(limbs, INK, 4) + shape('M61-48L59-66L74-54zM84-54L95-70L97-48z', INK) + face


def pointer():
    return shape('M0 0V44L11 34L19 53L29 49L21 31H36z', PAPER, 5)


def sitting():
    """Very pleased."""
    body = shape('M-44 0C-54-40-34-74 0-78C34-74 54-40 44 0z', INK, 4, PAPER)
    head = shape('M-34-84L-38-122L-14-104H14L38-122L34-84C32-64 16-58 0-58S-32-64-34-84z', INK, 4, PAPER)
    face = ''.join(circ(s * 15, -86, 7.5, SPOT) + circ(s * 15, -86, 2.4, INK, 0, 6) for s in (-1, 1)) + shape('M-4-76h8l-4 5z', SPOT) + ink(([(-10, -68), (-4, -65), (0, -70)], 2.6, 'both'), ([(0, -70), (4, -65), (10, -68)], 2.6, 'both'), *[([(s * 22, -76 + d), (s * 48, -80 + d * 2.4)], 2.2, 'out') for s in (-1, 1) for d in (0, 5)], fill=PAPER)
    return solid([([(34, -10), (66, -14), (78, -44), (66, -58)], 8, 5)], INK, 4) + body + head + face


def scene(p, W, H, spots, bw, per, floors, nap, land, new, lean, notes):
    rows = ''.join(board(14, f, W - 28) for f in floors)
    (nx, ny), (lx, ly) = nap, land
    m = 'opacity:{};transform:translate({}px,{}px)'.format
    out = rect(0, 0, W, H, PAPER) + rect(0, 0, W, H, 'url(#t1)') + rows + shelf(p, spots, bw, lean, per)
    (ax, ay), (bx, by), (cx, cy) = notes
    out += g(caption('TWENTY VOLUMES.\nONE FOR EVERY SKILL.', ax, ay, 25), p.appear(0, STALK)) + g(caption('DO NOT WAKE\nTHE CAT.', bx, by, 22, INK, PAPER), p.appear(0, WAKE))
    out += g(cat(p, nx, ny), p.track([(0, 'opacity:1'), (WAKE, 'opacity:1'), (WAKE + .01, 'opacity:0'), (BACK + .4, 'opacity:0'), (BACK + .41, 'opacity:1'), (T, 'opacity:1')]))
    out += g(cat(p, nx, ny, dream=False) + awake(nx, ny), p.appear(WAKE, LEAP)) + g(g(text('!', nx - 58, ny - 78, 84, 'hit', fill=SPOT, edge=16, edgec=INK, slant=.1), p.slam(WAKE, (nx - 58, ny - 100), 2.2, 8)), p.appear(WAKE, LEAP))
    for i in range(4):
        out += arc(p, W, H, i, bw)
    # the mouse: clicks volume one, turns the arcs, teases the cat, regrets it
    x0, y0 = spots[0][0] - 6, spots[0][1] - 150
    tx, ty = (W - 60, H - 90) if W > 800 else (W - 70, 330)
    way = [(0, m(1, W + 20, 60)), (1.6, m(1, W + 20, 60)), (2.9, m(1, x0, y0)), (CLICK - .1, m(1, x0, y0)), (CLICK, m(1, x0 + 4, y0 + 7)), (CLICK + .12, m(1, x0, y0)), (ARCS[0], m(1, tx, ty))]
    for t in ARCS[1:] + (STALK,):
        way += [(t - .3, m(1, tx, ty)), (t - .18, m(1, tx + 4, ty + 7)), (t - .06, m(1, tx, ty))]
    way += [(STALK + 1.1, m(1, nx - 20, ny - 122)), (STALK + 1.5, m(1, nx + 6, ny - 108)), (STALK + 1.9, m(1, nx - 34, ny - 126)), (STALK + 2.3, m(1, nx + 4, ny - 112)), (LEAP, m(1, nx - 10, ny - 118)),
            (LAND, m(1, lx - 58, ly - 30)), (BACK, m(1, lx - 58, ly - 30)), (BACK + .01, m(0, lx - 58, ly - 30)), (T, m(0, lx - 58, ly - 30))]
    ptr = g(pointer(), p.track(way, 'ease-in-out'))
    out += g(sfx(p, 'CLICK!', x0 - 96, y0 - 26, 56, CLICK, SPOT, -8), p.appear(CLICK, ARCS[0]))
    # the pounce
    r = 'opacity:{};transform:translate({}px,{}px) rotate({}deg)'.format
    jump = p.track([(0, r(0, nx, ny - 30, -40)), (LEAP, r(0, nx, ny - 30, -40)), (LEAP + .01, r(1, nx, ny - 30, -40)), (LEAP + .3, r(1, nx + (lx - nx) * .45, min(ny, ly) - 48, -8)), (LAND - .04, r(1, lx - 20, ly - 46, 24)), (LAND, r(0, lx, ly - 30, 24)), (T, r(0, lx, ly - 30, 24))])
    out += g(g(leaping(), at='scale(1.1)'), jump)
    bmx, bmy = (W * .47, H * .62) if W > 800 else (W * .5, 560)
    out += g(g(shape(burst(bmx, bmy, 330 if W > 800 else 235, 128, 21, .24, 12), PAPER, 6), p.slam(LAND + .35, (bmx, bmy), .3, 6)) + sfx(p, 'CRASH!', bmx, bmy + 44, 150 if W > 800 else 118, LAND + .42, SPOT, -5), p.appear(LAND + .35, LAND + 1.9))
    s = 'transform:translateY({}px)'.format
    bounce = p.track([(0, s(-30)), (LAND, s(-30)), (LAND + .14, s(6)), (LAND + .26, s(0)), (T, s(0))])
    out += ptr + g(g(g(sitting() + solid([([(-20, -30), (-34, -14), (-32, -2)], 10, 9)], INK, 3.5), bounce), at=f'translate({lx} {ly}) scale(1.05)'), p.appear(LAND, BACK))
    out += g(g(caption('GOT IT.', lx - 84, ly - 118, 30, SPOT, INK, anchor='end'), p.pop(LAND + 2.1, (lx - 120, ly - 90))), p.appear(LAND, BACK))
    # and there is always another one on the way
    vx, vy, vh = new
    v = rect(-bw / 2, -vh, bw, vh, PAPER, 4) + rect(-bw / 2, -vh, bw, vh, 'url(#t1)') + rect(-bw / 2 + 5, -vh + 14, bw - 10, vh - 66, PAPER, 2.5) + text('?', 0, -vh / 2 - 26, 48, 'hit') + circ(0, -23, 14, INK) + text('21', 0, -16.5, 18, 'hit', fill=SPOT)
    out += g(g(v, at=f'translate({n(vx)} {vy})'), p.slam(NEW, (vx, vy - 90), 2.4, 10))
    w = 'transform:translate({}px,{}px)'.format
    write = p.loop(1.6, [(0, w(0, 0)), (.2, w(7, 9)), (.4, w(-3, 18)), (.6, w(8, 27)), (.8, w(-2, 36)), (1, w(0, 0))])
    out += g(g(g(g(PEN, at='scale(-.7 .7)'), write), at=f'translate({n(vx + 2)} {n(vy - vh / 2 + 12)})'), p.appear(NEW + .6))
    out += g(caption('VOLUME 21:\nSTILL BEING WRITTEN.', cx, cy, 25, SPOT, INK), p.pop(NEW + 1, (cx, cy + 30)))
    p.add(rect(1, 1, W - 2, H - 2, PAPER, 0, 10), p.panel([(14, 14), (W - 14, 14), (W - 14, H - 14), (14, H - 14)], out))


DESC = ('A shelf of twenty manga volumes, numbered from right to left, one per skill, in four story arcs. The storefront arc: ' + ', '.join(VOLS[:6]) + '. The back-end arc: ' + ', '.join(VOLS[6:12])
        + '. The A.I. arc: ' + ', '.join(VOLS[12:16]) + '. The tools arc: ' + ', '.join(VOLS[16:]) + '. A mouse pointer opens them one by one, until the cat asleep on the shelf wakes up and pounces. Crash! '
        'Every book goes back in order, and volume 21 is still being written.')


def board(x, y, w):
    return rect(x, y, w, 20, INK) + rect(x, y + 5, w, 4, PAPER) + shape(poly([(x, y + 20), (x + w, y + 20), (x + w - 18, y + 34), (x + 18, y + 34)]), 'url(#t3)')


if __name__ == '__main__':
    p = Page(1000, 440, DESC, T)
    bw = 37
    scene(p, 1000, 440, [(966 - bw * (k + .5), 380) for k in range(20)], bw, 20, [380], (98, 380), (850, 166), (966 - bw * 20.5, 380, 206), 14, [(800, 46), (112, 180), (330, 54)])
    p.save('../shelf.svg')
    p = Page(520, 960, DESC, T)
    bw = 42
    scene(p, 520, 960, [(480 - bw * (k % 10 + .5), (372, 662)[k // 10]) for k in range(20)], bw, 10, [372, 662, 900], (112, 900), (390, 158), (480 - bw * .5, 900, 180), 11, [(340, 50), (270, 756), (200, 706)])
    p.save('../shelf-small.svg')
