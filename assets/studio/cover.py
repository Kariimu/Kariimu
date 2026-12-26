"""The opening page. It reads right to left: title, spec, the question, the answer, the launch."""
from hero import *

T = 18


def caption(s, x, y, size=22, fill=INK, col=PAPER, pad=10, anchor='middle', slant=.1):
    lines = s.split('\n')
    w = max(width(l, size) for l in lines) + pad * 2
    h = len(lines) * size * 1.12 + pad * 1.1
    x0 = {'middle': x - w / 2, 'start': x, 'end': x - w}[anchor]
    return rect(x0, y, w, h, fill, 3) + text(s, x0 + w / 2, y + size + pad * .28, size, fill=col, slant=slant)


def title(p, pts, cx, cy, k=1.0, name_y=452, left=612, right=986, size=88):
    """Cover art: one person, split down the middle into the two jobs."""
    top, bot = min(y for _, y in pts), max(y for _, y in pts)
    rays = p.boil([focus(cx, cy, 150 * k, 700, 84, s, .02) for s in (2, 9, 5)], .54)
    zig = [(cx + 62 * k, top - 10), (cx + 36 * k, cy - 46 * k), (cx + 48 * k, cy - 30 * k), (cx + 24 * k, cy + 94 * k), (cx + 38 * k, cy + 110 * k), (cx + 4 * k, bot + 10)]
    R, L = poly(zig + [(right + 60, bot + 10), (right + 60, top - 10)]), poly(zig + [(left - 60, bot + 10), (left - 60, top - 10)])
    at = f'translate({n(cx)} {n(cy)}) scale({k})'
    pm = g(shape(R, SPOT) + p.boil([focus(cx, cy, 165 * k, 700, 70, s, .02) for s in (4, 12, 7)], .54) + g(bust(p, 'pm', 'smile'), at=at), extra=p.clip(R))
    dev = g(shape(L, PAPER) + rays + g(bust(p, 'dev', 'smile'), at=at), extra=p.clip(L))
    line = 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in zig)
    bolt = ''.join(f'<path d="{line}" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((INK, 13), (PAPER, 6)))
    y, mid = name_y, (left + right) / 2
    slab = shape(poly([(left - 40, y - 4), (right + 20, y - 40), (right + 20, bot + 20), (left - 60, bot + 20)]), INK, 5, PAPER)
    name = g(text('KARIM EHAB', mid, y + 62, size, 'hit', fill=PAPER, slant=.14, track=1), at=f'rotate(-3 {mid} {y + 40})')
    strip = lambda s, yy, f, c: (lambda w: shape(poly([(mid - w / 2 - 12, yy), (mid + w / 2 + 20, yy), (mid + w / 2 + 12, yy + 36), (mid - w / 2 - 20, yy + 36)]), f)
                                 + text(s, mid, yy + 28, 25, 'hit', fill=c, slant=.12, track=.6))(width(s, 25, 'hit', .6))
    return p.panel(pts, dev + pm + bolt + slab + name + strip('TECHNICAL PRODUCT MANAGER', y + 86, SPOT, INK) + strip('SALLA & ZID THEME DEVELOPER', y + 128, PAPER, INK))


def spec(p, pts, cx, cy, t, k=.84):
    """A sheet fills up under a dip pen."""
    rows, d, t0 = [(-28, 118), (-4, 104), (20, 122), (44, 86), (68, 110)], '', t + .5
    path = [(0, 'transform:translate(-62px,-70px)'), (t0, 'transform:translate(-62px,-70px)')]
    for i, (y, w) in enumerate(rows):
        a, b = t0 + i * .42, t0 + i * .42 + .32
        c = p.track([(0, 'transform:scaleX(0)'), (a, 'transform:scaleX(0)'), (b, 'transform:scaleX(1)'), (p.T, 'transform:scaleX(1)')], origin=(-62, y))
        d += g(ink(([(-62, y), (-62 + w * .3, y - 2), (-62 + w * .6, y + 2), (-62 + w, y)], 6, 'flat')), c)
        path += [(a, f'transform:translate(-62px,{y}px)'), (b, f'transform:translate({-62 + w}px,{y}px)')]
    path += [(t0 + 2.3, 'transform:translate(28px,84px)'), (p.T, 'transform:translate(28px,84px)')]
    sheet = (g(rect(-84, -118, 176, 240, INK), at='translate(9 10)') + rect(-84, -118, 176, 240, PAPER, 4) + text('SPEC', 4, -62, 52, 'hit', slant=.1)
             + shape('M92-118V-92L66-118z', 'url(#t3)') + ink(([(66, -118), (66, -92), (92, -92)], 3, 'flat')))
    tick = g(shape('M20 100l12 14l30-40', 'none', 11), p.pop(t0 + 2.35, (40, 95)))
    art = (shape(poly(pts), 'url(#t2)') + rush(cx - 200, cy - 180, 400, 400, 16, 4, -35, PAPER, 14)
           + g(sheet + d + tick + g(PEN, p.track(path, 'ease-in-out')), at=f'translate({n(cx)} {n(cy)}) rotate(-7) scale({k})'))
    return art


def ask(p, pts, cx, cy, bx, by, t, k=.84):
    bg = shape(poly(pts), PAPER) + shape(poly(pts), 'url(#t1)') + ''.join(rush(cx - 320, cy - 190, 640, 400, 26, s, 90, PAPER, 9) for s in (3,))
    halo = circ(cx, cy - 8, 165 * k, PAPER)
    say = g(bubble(bx, by, 86, 62, (bx + 92, by + 74)) + text('SO...\nWHO BUILDS\nTHIS?', bx, by - 18, 25), p.pop(t + .45, (bx + 80, by + 50)))
    return bg + halo + g(bust(p, 'pm', 'doubt', -1.3, True), at=f'translate({n(cx)} {n(cy)}) scale({k})') + say


def extras(p, cx, cy, k, t):
    """A glint on the smile, and music leaking out of the headphones."""
    star = 'M0-26Q3-3 26 0Q3 3 0 26Q-3 3-26 0Q-3-3 0-26z'
    tx, ty = cx - 64 * k, cy + 84 * k
    s = 'opacity:{};transform:scale({}) rotate({}deg)'.format
    glint = g(g(shape(star, PAPER, 3), at=f'translate({n(tx)} {n(ty)})'), p.loop(4.2, [(0, s(0, .1, 0)), (.3, s(0, .1, 0)), (.36, s(1, 1.15, 40)), (.44, s(1, .9, 70)), (.52, s(0, .1, 100)), (1, s(0, .1, 100))], (tx, ty)))
    out, nx, ny = '', cx + 118 * k, cy + 6 * k
    m = 'opacity:{};transform:translate({}px,{}px) rotate({}deg)'.format
    for i, d in enumerate(('M0 0a8 6 0 1 1-1-4V-32L18-37V-9a8 6 0 1 1-4-5V-27L3-24V0z', 'M0 0a8 6 0 1 1-1-4V-32Q12-26 10-12Q7-20 3-20V0z')):
        out += g(g(shape(d, INK, 2.5, PAPER), at=f'translate({n(nx)} {n(ny)})'), p.loop(3, [(0, m(0, 0, 0, -10)), (.15, m(1, 5, -14, 8)), (.75, m(1, 22, -62, -8)), (1, m(0, 28, -80, 6))], (nx, ny), 'linear', -1.5 * i, m(1, 8 + 12 * i, -18 - 34 * i, 0)))
    return glint + out


def answer(p, pts, cx, cy, bx, by, t, k=.96):
    bg = shape(poly(pts), SPOT) + p.boil([focus(cx, cy, 150 * k, 620, 76, s, .024) for s in (21, 22, 23)], .42)
    say = g(shape(burst(bx, by, 78, 54, 15, .2, 5), PAPER, 4) + text('ALSO\nME.', bx, by - 3, 31, slant=.08), p.slam(t + .5, (bx, by), 1.8))
    return bg + g(g(bust(p, 'dev', 'keen', -2.1, True), at=f'translate({n(cx)} {n(cy)}) rotate(4) scale({k})') + extras(p, cx, cy, k, t), p.slam(t + .06, (cx, cy), 1.5, 5)) + say


def store(p, pts, cx, cy, t, k=1.0):
    w, h = 220, 168
    x, y = -w / 2, -h / 2
    page = rect(x + 9, y + 10, w, h, INK, r=6) + rect(x, y, w, h, PAPER, 4.5, 6) + rect(x, y, w, 26, INK, r=5)
    page += ''.join(circ(-x - 15 - i * 15, y + 13, 4.4, c) for i, c in enumerate((SPOT, PAPER, PAPER))) + rect(x + 12, y + 7, w - 78, 12, PAPER, r=6)
    page += rect(x + 12, y + 36, w - 24, 50, SPOT, 3) + ink(([(-x - 26, y + 52), (20, y + 52)], 7, 'flat'), ([(-x - 26, y + 68), (46, y + 68)], 5, 'flat')) + circ(x + 50, y + 61, 17, PAPER, 3) + circ(x + 50, y + 61, 7, INK)
    for i in range(3):
        a = -x - 12 - (i + 1) * 60 - i * 8
        page += rect(a, y + 96, 60, 40, PAPER, 3) + rect(a, y + 96, 60, 40, f'url(#t{3 - i})') + ink(([(a + 60, y + 146), (a + 18, y + 146)], 5, 'flat')) + rect(a + 34, y + 152, 26, 8, INK, r=4)
    bg = shape(poly(pts), PAPER) + p.boil([focus(cx, cy, 120, 560, 84, s, .026, .8) for s in (31, 32, 33)], .42)
    boom = g(shape(burst(cx, cy, 178 * k, 146 * k, 20, .2, 8), PAPER, 5), p.slam(t + .3, (cx, cy), .2, 20))
    win = g(g(page, at=f'translate({n(cx)} {n(cy)}) rotate(4) scale({k})'), p.slam(t + .38, (cx, cy), 2.4, -14))
    lx, ly = cx + 34, cy - 92 * k
    live = g(g(text('LIVE!', lx, ly + 24, 74, 'hit', fill=SPOT, slant=.16, edge=17, edgec=INK, track=2), at=f'rotate(-8 {n(lx)} {n(ly)})'), p.slam(t + .95, (lx, ly), 2.6, 10))
    ax, ay = cx - 34, cy + 90 * k
    ar = g(g(text(arabic('مباشر'), ax, ay + 14, 60, 'ar', fill=PAPER, edge=16, edgec=INK), at=f'rotate(-6 {n(ax)} {n(ay)})'), p.slam(t + 1.25, (ax, ay), 2.4, -8))
    return bg + boom + win + live + ar


def turn(p, x, y, w, h):
    """The page turns to white just before the loop starts again."""
    s = 'transform:translateX({}px)'.format
    c = p.track([(0, s(-w - 60)), (.02, s(-w - 60)), (p.T - .55, s(-w - 60)), (p.T - .2, s(0)), (p.T, s(0))], rest=s(-w - 60))
    lead = [(x + w + 40, y - 10), (x + w, y + h + 10), (x - 20, y + h + 10), (x - 20, y - 10)]
    return g(shape(poly(lead), PAPER, 6), c)


def wide():
    p = Page(1000, 640, DESC, T, 1.2)
    p.add(rect(1, 1, 998, 638, PAPER, 0, 10))
    p.add(g(cells(p, [[(388, 14), (656, 14), (629, 306), (354, 306)], [(14, 14), (376, 14), (342, 306), (14, 306)],
                      [(341, 318), (628, 318), (600, 626), (301, 626)], [(14, 318), (329, 318), (289, 626), (14, 626)]],
                  dict(spec=(494, 204), ask=(264, 186, 98, 80), answer=(446, 498, 566, 362), store=(158, 476))), extra=p.clip('M0 0H662L604 640H0z')))
    p.add(title(p, [(669, 14), (986, 14), (986, 626), (612, 626)], 826, 214, 1.0, 458, 634, 982, 69))
    p.save('../cover.svg')


def small():
    p = Page(620, 1100, DESC, T, 1.2)
    p.add(rect(1, 1, 618, 1098, PAPER, 0, 10))
    p.add(g(cells(p, [[(338, 486), (606, 486), (606, 778), (308, 778)], [(14, 486), (326, 486), (296, 778), (14, 778)],
                      [(332, 790), (606, 790), (606, 1086), (302, 1086)], [(14, 790), (320, 790), (290, 1086), (14, 1086)]],
                  dict(spec=(456, 676), ask=(222, 664, 102, 554), answer=(440, 972, 540, 842), store=(154, 944))), extra=p.clip('M0 480H620V1100H0z')))
    p.add(title(p, [(14, 14), (606, 14), (606, 474), (14, 474)], 310, 148, .84, 300, 14, 606, 84))
    p.save('../cover-small.svg')


def cells(p, polys, at):
    a, b, c, d = polys
    out = ''.join(shape(poly(q), 'none', 2, '#d9d9d9') for q in polys)  # pencil layout under the ink
    out += p.panel(a, spec(p, a, *at['spec'], .3) + caption('FIRST, I WRITE\nTHE SPEC.', a[1][0] - 14, a[0][1] + 12, 21, anchor='end'), p.appear(.3))
    out += p.panel(b, ask(p, b, *at['ask'], 3.4), p.appear(3.4))
    out += p.panel(c, answer(p, c, *at['answer'], 5.6), p.appear(5.6))
    out += p.panel(d, store(p, d, *at['store'], 7.5), p.appear(7.5))
    xs, ys = [x for q in polys for x, _ in q], [y for q in polys for _, y in q]
    return out + turn(p, min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))


DESC = ('A manga page that reads right to left. Cover: Karim Ehab, technical product manager and Salla and Zid theme developer, drawn as one person split into two: '
        'suit and tie on one side, headphones and hoodie on the other. Panel one: a pen fills in a spec. Panel two: he asks, so who builds this? '
        'Panel three: also me. Panel four: the store goes live.')

if __name__ == '__main__':
    wide()
    small()
