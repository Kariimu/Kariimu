"""The skills, as collected volumes. Volume one is on the right, of course."""
from hero import *

VOLS = ['SALLA', 'ZID', 'REACT', 'JAVASCRIPT', 'HTML & CSS', 'RTL DESIGN', 'PYTHON', 'FASTAPI', 'FLASK', 'PHP',
        'POSTGRESQL', 'FIREBASE', 'TENSORFLOW', 'PYTORCH', 'YOLOV8', 'OPENCV', 'DOCKER', 'LINUX', 'GIT', 'POWER BI']
LOOK = [(SPOT, INK, 0), (INK, PAPER, 0), (PAPER, INK, 0), (PAPER, INK, 1), (INK, SPOT, 0), (PAPER, INK, 0), (SPOT, INK, 0), (PAPER, INK, 1), (INK, PAPER, 0), (PAPER, INK, 0)]


def row(p, vols, first, right, floor, w, T):
    rnd, out, x = random.Random(first + 4), '', right
    for i, v in enumerate(vols):
        k = first + i
        fill, col, tone = LOOK[k % 10]
        h = 206 + rnd.choice((0, 8, 16, 22))
        bw = w + rnd.choice((-2, 0, 2))
        x -= bw
        y, cx = floor - h, x + bw / 2
        s = rect(x, y, bw, h, fill, 4) + (rect(x, y, bw, h, 'url(#t1)') if tone else '')
        s += ink(([(x + 5, y + 12), (x + bw - 5, y + 12)], 3, 'flat'), ([(x + 5, floor - 44), (x + bw - 5, floor - 44)], 3, 'flat'), fill=col)
        tw = width(v, 27, 'hit', .8)
        if tone:
            s += rect(cx - 16, y + 18, 32, h - 68, PAPER)
        s += g(text(v, 0, 10, min(27, 27 * (h - 74) / tw), 'hit', fill=col, track=.8), at=f'translate({n(cx)} {n(y + 16 + (h - 64) / 2)}) rotate(90)')
        s += circ(cx, floor - 23, 13, col) + text(str(k + 1), cx, floor - 16.5, 18, 'hit', fill=fill)
        t = .7 + ((k * 7) % 20) * (T - 1.5) / 20          # every volume gets its moment
        m = 'transform:translateY({}px) rotate({}deg)'.format
        out += g(s, p.track([(0, m(0, 0)), (t, m(0, 0)), (t + .18, m(-34, -3)), (t + .75, m(-30, -2)), (t + .95, m(0, 0)), (t + 1.02, m(-5, .6)), (t + 1.1, m(0, 0)), (T, m(0, 0))], 'ease-out', origin=(cx, floor)))
    return out, x


def cat(p, x, y):
    tail = p.loop(2.8, [(0, 'transform:rotate(-7deg)'), (.5, 'transform:rotate(16deg)'), (1, 'transform:rotate(-7deg)')], (96, -14))
    breath = p.loop(3.4, [(0, 'transform:scaleY(1)'), (.5, 'transform:scaleY(1.06)'), (1, 'transform:scaleY(1)')], (0, 0))
    ear = p.loop(4.1, [(0, 'transform:rotate(0deg)'), (.86, 'transform:rotate(0deg)'), (.9, 'transform:rotate(-16deg)'), (.94, 'transform:rotate(0deg)'), (1, 'transform:rotate(0deg)')], (-70, -52))
    z = ''
    for i in range(3):
        c = p.loop(3.6, [(0, 'opacity:0;transform:translate(0,0) scale(.4)'), (.2, 'opacity:1;transform:translate(8px,-14px) scale(.7)'), (.8, 'opacity:1;transform:translate(30px,-52px) scale(1.15)'), (1, 'opacity:0;transform:translate(36px,-62px) scale(1.2)')], (-52, -76), 'linear', -1.2 * i, 'opacity:1;transform:translate(%dpx,%dpx) scale(%s)' % (11 * i, -20 * i, .6 + i * .25))
        z += g(text('Z', -52, -70, 30, 'hit', fill=INK, slant=.15, edge=7), c)
    body = shape('M-60 0C-64-52-10-78 40-70C92-62 112-34 108 0z', INK) + ink(([(30, -10), (58, -34), (86, -16)], 3, 'both'), fill=PAPER)
    head = shape('M-98 0C-112-20-104-46-78-50C-50-52-34-36-38-14Q-40 0-54 0z', INK, 3, PAPER) + g(shape('M-76-44L-62-70L-50-40z', INK, 3, PAPER), ear) + shape('M-100-34L-102-62L-80-46z', INK, 3, PAPER)
    face = ink(([(-94, -22), (-87, -17), (-80, -22)], 3, 'both'), ([(-66, -22), (-59, -17), (-52, -22)], 3, 'both'), fill=PAPER) + shape('M-77-14h7l-3.5 4z', SPOT)
    return g(g(ink(([(92, -10), (124, 4), (128, 40), (112, 62), (122, 82)], 15, 'out')), tail) + g(body, breath) + head + face + z, at=f'translate({x} {y}) scale(.76)')


DESC = 'A shelf of manga volumes, numbered from right to left, one per skill: ' + ', '.join(VOLS) + '. A black cat sleeps on the shelf.'


def board(x, y, w):
    return rect(x, y, w, 20, INK) + rect(x, y + 5, w, 4, PAPER) + shape(poly([(x, y + 20), (x + w, y + 20), (x + w - 18, y + 34), (x + 18, y + 34)]), 'url(#t3)')


if __name__ == '__main__':
    T = 16
    p = Page(1000, 356, DESC, T)
    pts = [(14, 14), (986, 14), (986, 342), (14, 342)]
    a, x = row(p, VOLS, 0, 966, 296, 39, T)
    p.add(rect(1, 1, 998, 354, PAPER, 0, 10), p.panel(pts, rect(0, 0, 1000, 356, 'url(#t1)') + board(14, 296, 972) + a + cat(p, 106, 297)))
    p.save('../shelf.svg')
    p = Page(520, 640, DESC, T)
    a, _ = row(p, VOLS[:10], 0, 482, 290, 44, T)
    b, _ = row(p, VOLS[10:], 10, 482, 586, 44, T)
    p.add(rect(1, 1, 518, 638, PAPER, 0, 10), p.panel([(14, 14), (506, 14), (506, 626), (14, 626)], rect(0, 0, 520, 640, 'url(#t1)') + board(14, 290, 492) + a + board(14, 586, 492) + b))
    p.save('../shelf-small.svg')
