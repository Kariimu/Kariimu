"""The opening page: the cover portrait, and beside it a store's whole journey in three page turns.
It reads right to left. Plan: listen, spec, design, a question. Build: the answer, build, test, fix. Grow: review, launch, measure, improve."""
from hero import *

T = 36
PLAN, BUILD, GROW = (.3, 2.7, 5.4, 8.0), (11.0, 13.0, 15.8, 19.0), (22.0, 24.9, 27.4, 30.0)
TURNS = (10.7, 21.7, T)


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


def window():
    """The finished store in a browser, laid out right to left."""
    w, h = 220, 168
    x, y = -w / 2, -h / 2
    page = rect(x + 9, y + 10, w, h, INK, r=6) + rect(x, y, w, h, PAPER, 4.5, 6) + rect(x, y, w, 26, INK, r=5)
    page += ''.join(circ(-x - 15 - i * 15, y + 13, 4.4, c) for i, c in enumerate((SPOT, PAPER, PAPER))) + rect(x + 12, y + 7, w - 78, 12, PAPER, r=6)
    page += rect(x + 12, y + 36, w - 24, 50, SPOT, 3) + ink(([(-x - 26, y + 52), (20, y + 52)], 7, 'flat'), ([(-x - 26, y + 68), (46, y + 68)], 5, 'flat')) + circ(x + 50, y + 61, 17, PAPER, 3) + circ(x + 50, y + 61, 7, INK)
    for i in range(3):
        a = -x - 12 - (i + 1) * 60 - i * 8
        page += rect(a, y + 96, 60, 40, PAPER, 3) + rect(a, y + 96, 60, 40, f'url(#t{3 - i})') + ink(([(a + 60, y + 146), (a + 18, y + 146)], 5, 'flat')) + rect(a + 34, y + 152, 26, 8, INK, r=4)
    return page


def store(p, pts, cx, cy, t, k=1.0):
    page = share(p, 'window', window)
    bg = shape(poly(pts), PAPER) + p.boil([focus(cx, cy, 120, 560, 84, s, .026, .8) for s in (31, 32, 33)], .42)
    boom = g(shape(burst(cx, cy, 178 * k, 146 * k, 20, .2, 8), PAPER, 5), p.slam(t + .3, (cx, cy), .2, 20))
    win = g(g(page, at=f'translate({n(cx)} {n(cy)}) rotate(4) scale({k})'), p.slam(t + .38, (cx, cy), 2.4, -14))
    lx, ly = cx + 34, cy - 92 * k
    live = g(g(text('LIVE!', lx, ly + 24, 74, 'hit', fill=SPOT, slant=.16, edge=17, edgec=INK, track=2), at=f'rotate(-8 {n(lx)} {n(ly)})'), p.slam(t + .95, (lx, ly), 2.6, 10))
    ax, ay = cx - 34, cy + 90 * k
    ar = g(g(text(arabic('مباشر'), ax, ay + 14, 60, 'ar', fill=PAPER, edge=16, edgec=INK), at=f'rotate(-6 {n(ax)} {n(ay)})'), p.slam(t + 1.25, (ax, ay), 2.4, -8))
    return bg + boom + win + live + ar


def screen(ink_=True, banner=SPOT):
    """A phone, 124 by 226, centred. Without ink it is only the wireframe."""
    f = lambda c: c if ink_ else PAPER
    out = rect(-54, -104, 116, 220, INK, r=16) if ink_ else ''
    out += rect(-62, -113, 124, 226, INK if ink_ else PAPER, 4, 16) + rect(-54, -98, 108, 192, PAPER, 0 if ink_ else 3, 5) + rect(-16, -108, 32, 5, '#777' if ink_ else INK, r=2)
    out += ink(([(46, -86), (28, -86)], 5, 'flat'), ([(46, -78), (28, -78)], 5, 'flat')) + circ(-42, -82, 6, f(INK), 3)
    out += rect(-46, -68, 92, 50, f(banner), 3)
    if ink_:
        out += ink(([(38, -52), (2, -52)], 7, 'flat'), ([(38, -38), (14, -38)], 5, 'flat')) + circ(-26, -43, 13, PAPER, 3)
    else:
        out += ink(([(-46, -68), (46, -18)], 2.5, 'flat'), ([(46, -68), (-46, -18)], 2.5, 'flat'))
    for i in range(4):
        x, y = 3 - (i % 2) * 49, -8 + (i // 2) * 46
        out += rect(x, y, 43, 30, PAPER, 3) + (rect(x, y, 43, 30, f'url(#t{1 + i % 3})') if ink_ else ink(([(x, y), (x + 43, y + 30)], 2, 'flat'))) + ink(([(x + 43, y + 37), (x + 16, y + 37)], 4, 'flat'))
    return out + rect(-46, 82 - 2, 92, 10, f(INK), 0 if ink_ else 2.5, 5)


def bug(dead=False):
    """What testing is for."""
    legs = [([(s * 20, y), (s * (46 + 4 * i), y - 16 + i * 8), (s * (54 + 6 * i), y + 4 + i * 14)], 7, 'out') for s in (-1, 1) for i, y in enumerate((-14, 4, 22))]
    feel = [([(s * 8, -40), (s * 16, -62), (s * 34, -70)], 5, 'out') for s in (-1, 1)]
    eyes = (ink(*[([(x - 7, -39 + a), (x + 7, -39 - a)], 4.5, 'flat') for x in (-10, 10) for a in (6, -6)], fill=SPOT) if dead else shape('M-19-46L-3-36L-15-32zM19-46L3-36L15-32z', SPOT))
    return (ink(*legs, *feel) + circ(0, 8, 30, INK, 4, 38) + circ(0, -36, 22, INK, ry=17) + ink(([(0, -18), (1, 14), (0, 44)], 4, 'both'), fill=PAPER)
            + circ(-13, 2, 5, PAPER) + circ(13, 2, 5, PAPER) + circ(-12, 22, 4, PAPER) + circ(12, 22, 4, PAPER) + eyes)


def tick(x, y, k=1):
    return ink(([(x - 9 * k, y), (x - 2 * k, y + 8 * k), (x + 12 * k, y - 12 * k)], 6 * k, 'flat'))


def sfx(p, words, x, y, size, t, fill=SPOT, rot=-8):
    return g(g(text(words, x, y, size, 'hit', fill=fill, slant=.16, edge=size * .22, edgec=INK, track=1.5), at=f'rotate({rot} {n(x)} {n(y)})'), p.slam(t, (x, y - size * .3), 2.6, 10))


def listen(p, pts, cx, cy, t):
    bg = shape(poly(pts), PAPER) + shape(poly(pts), 'url(#t1)') + circ(cx - 60, cy + 40, 130, PAPER)
    him = g(bust(p, 'pm', 'smile', -3), at=f'translate({n(cx - 68)} {n(cy + 42)}) scale(.74)')
    say = g(bubble(cx + 58, cy - 92, 72, 42, (cx + 150, cy - 34)) + text('I NEED\nA STORE!', cx + 58, cy - 97, 25), p.pop(t + .4, (cx + 130, cy - 50)))
    back = g(bubble(cx - 65, cy - 110, 50, 24, (cx - 58, cy - 62)) + text('GO ON...', cx - 65, cy - 103, 19), p.pop(t + 1.4, (cx - 62, cy - 70)))
    return bg + him + say + back


def design(p, pts, cx, cy, t):
    """Every screen starts as a sketch and ends in ink."""
    grid = ink(*[([(cx - 170 + i * 24, cy - 170), (cx - 170 + i * 24, cy + 170)], 1.4, 'flat', 2) for i in range(15)], *[([(cx - 180, cy - 168 + i * 24), (cx + 180, cy - 168 + i * 24)], 1.4, 'flat', 2) for i in range(15)], fill='#b98f00')
    far = g(g(share(p, 'wire', lambda: screen(False)), at=f'translate({n(cx + 72)} {n(cy + 34)}) rotate(9) scale(.8)'), p.slide(t + .35, 220, 40))
    c = f'translate({n(cx - 42)} {n(cy + 26)}) rotate(-6)'
    near = g(g(share(p, 'wire', lambda: screen(False)), at=c), p.slide(t + .1, -260, 60)) + g(g(screen(), at=c), p.slam(t + 1.35, (cx - 42, cy + 26), 1.5, 4))
    way = [(0, 'transform:translate(150px,-150px)'), (t + .4, 'transform:translate(150px,-150px)')]
    way += [(t + .55 + i * .12, f'transform:translate({x}px,{y}px)') for i, (x, y) in enumerate(((-90, -40), (6, -52), (-86, -6), (10, -12), (-84, 40), (8, 30), (40, 60)))]
    way += [(t + 1.5, 'transform:translate(44px,58px)'), (T, 'transform:translate(44px,58px)')]
    return shape(poly(pts), SPOT) + grid + far + near + g(g(PEN, p.track(way, 'ease-in-out')), at=f'translate({n(cx)} {n(cy)})') + g(caption('THEN,\nEVERY SCREEN.', pts[1][0] - 14, pts[0][1] + 12, 20, anchor='end'), p.pop(t + .3, (cx + 60, cy - 110)))


def build(p, pts, cx, cy, t):
    """A line of code, a piece of the store. A line of code, a piece of the store."""
    out = shape(poly(pts), INK) + rush(cx - 190, cy - 170, 380, 340, 26, 8, -20, '#3d3d3d', 7)
    y = cy - 78
    for i, (tag, h) in enumerate((('<Header/>', 28), ('<Gallery/>', 56), ('<Bundles/>', 48), ('<Cart/>', 30))):
        q, x, w = t + .4 + i * .5, cx + 2 - i * 4, 122
        b = rect(x, y, w, h, SPOT if i in (1, 3) else PAPER, 3.5, 3, INK)
        if i == 0:
            b += circ(x + w - 15, y + h / 2, 6, INK) + ink(([(x + 12, y + 14), (x + 62, y + 14)], 5, 'flat'))
        elif i == 1:
            b += ''.join(rect(x + 9 + k * 37, y + 9, 31, h - 18, PAPER, 3) + rect(x + 9 + k * 37, y + 9, 31, h - 18, f'url(#t{k + 1})') for k in range(3))
        elif i == 2:
            b += ''.join(circ(x + 24 + k * 37, y + h / 2, 13, INK if k == 1 else PAPER, 3) for k in range(3)) + ink(*[([(x + 38 + k * 37, y + h / 2), (x + 48 + k * 37, y + h / 2)], 4, 'flat') for k in range(2)])
        else:
            b += text('ADD TO CART', x + w / 2, y + 21, 17, 'hit', track=.6)
        out += g(text(tag, x - 12, y + h / 2 + 7, 19, 'say', 'end', PAPER), p.appear(q)) + g(b, p.slam(q + .16, (x + w / 2, y + h / 2), 2.2, 6))
        y += h + 7
    return out + sfx(p, 'TAK! TAK!', cx + 16, cy - 96, 36, t + .5, SPOT, -5)


def test(p, pts, cx, cy, t):
    out = shape(poly(pts), PAPER) + shape(poly(pts), 'url(#t2)')
    out += g(screen(), at=f'translate({n(cx - 54)} {n(cy + 8)}) rotate(-4) scale(1.02)')
    s = 'transform:translate({}px,{}px)'.format                      # a finger tries everything
    way = p.track([(0, s(-20, -40)), (t + .3, s(-20, -40)), (t + .5, s(-72, -34)), (t + .85, s(-34, 26)), (t + 1.2, s(-76, 70)), (t + 1.6, s(-46, 88)), (T, s(-46, 88))], 'ease-in-out')
    for i, w in enumerate(('SEARCH', 'CART', 'ARABIC', 'COUPON')):
        x, y, q = cx + 26 - i * 5, cy - 84 + i * 40, t + .5 + i * .36
        out += rect(x + 4, y + 5, 104, 32, INK) + rect(x, y, 104, 32, PAPER, 3.5) + text(w, x + 36, y + 23, 19, 'hit', 'start') + rect(x + 7, y + 7, 18, 18, PAPER, 3)
        out += g(tick(x + 14, y + 16, .95) if i < 3 else rect(x, y, 104, 32, INK, 3.5) + text(w, x + 36, y + 23, 19, 'hit', 'start', SPOT) + ink(([(x + 9, y + 8), (x + 24, y + 24)], 6, 'flat'), ([(x + 24, y + 8), (x + 9, y + 24)], 6, 'flat'), fill=SPOT), p.pop(q, (x + 14, y + 16)))
    out += g(g(circ(0, 0, 17, PAPER, 3.5) + circ(0, 0, 9, SPOT, 3), way), at=f'translate({n(cx)} {n(cy)})')
    m = 'opacity:{};transform:translate({}px,{}px) rotate({}deg)'.format
    crawl = p.track([(0, m(0, 0, 60, 0)), (t + 1.75, m(0, 0, 60, 0)), (t + 1.77, m(1, 0, 60, -8)), (t + 1.95, m(1, 5, 34, 8)), (t + 2.15, m(1, -5, 10, -8)), (t + 2.35, m(1, 0, -8, 0)), (T, m(1, 0, -8, 0))])
    return out + g(g(share(p, 'bug', bug), crawl), at=f'translate({n(cx - 56)} {n(cy + 24)}) scale(1.08)') + sfx(p, 'BUG!', cx - 44, cy - 78, 66, t + 2.2, PAPER)


def fix(p, pts, cx, cy, t):
    x, y, q = cx - 22, cy + 38, t + .8
    m = 'transform:translate({}px,{}px) rotate({}deg)'.format
    run = p.track([(0, m(-190, 40, 30)), (t + .1, m(-190, 40, 30)), (t + .3, m(-90, -14, -14)), (t + .5, m(-30, 16, 12)), (t + .68, m(0, 0, 0)), (T, m(0, 0, 0))])
    stab = p.track([(0, m(260, -300, 0)), (q - .14, m(260, -300, 0)), (q, m(0, 8, 0)), (q + .08, m(0, 0, 3)), (q + .16, m(0, 2, -2)), (q + .26, m(0, 0, 0)), (T, m(0, 0, 0))])
    out = shape(poly(pts), SPOT) + p.boil([focus(x, y, 110, 420, 70, k, .03) for k in (51, 52)], 1)
    out += g(shape(burst(x, y, 124, 96, 17, .3, 9), PAPER, 5), p.slam(q, (x, y), .2, 14))
    out += g(g(g(share(p, 'bug', bug), p.appear(0, q)) + g(g(bug(True), at='scale(1.16 .9)'), p.appear(q)), run), at=f'translate({n(x)} {n(y)})')
    out += g(g(g(PEN, at='scale(1.35)'), stab), at=f'translate({n(x)} {n(y + 4)})')
    drops = ink(*[([(x + math.cos(a) * 62, y + math.sin(a) * 52), (x + math.cos(a) * 96, y + math.sin(a) * 80)], 9, 'out') for a in (2.5, 3.1, 3.7, .2, .75, 1.9)])
    return out + g(drops, p.pop(q + .04, (x, y))) + sfx(p, 'FIXED!', cx - 10, cy - 78, 62, q + .35, PAPER) + g(caption('AND TESTED AGAIN.', pts[3][0] + 16, pts[2][1] - 74, 17, anchor='start'), p.pop(q + 1.0, (cx - 60, cy + 90)))


def review(p, pts, cx, cy, t):
    """The client holds it before anybody else does."""
    x, y, q = cx - 34, cy + 34, t + 1.45
    out = shape(poly(pts), PAPER) + shape(poly(pts), 'url(#t1)') + circ(x, y, 138, PAPER)
    palm = shape(poly(curve([(-70, 190), (-88, 110), (-84, 40), (-66, 24), (-40, 60), (50, 70), (84, 96), (96, 190)], 6)), PAPER, 5)
    grip = ''.join(shape(poly(curve([(-58, yy - 11), (-76, yy - 13), (-86, yy), (-76, yy + 13), (-52, yy + 11)], 5)), PAPER, 4.5) for yy in (22, 48, 74))
    thumb = p.track([(0, 'transform:rotate(0deg)'), (t + .55, 'transform:rotate(0deg)'), (t + .7, 'transform:rotate(-13deg)'), (t + .85, 'transform:rotate(0deg)'), (T, 'transform:rotate(0deg)')], origin=(96, 150))
    hand = g(shape(poly(curve([(120, 190), (102, 90), (70, 34), (42, 4), (24, 10), (30, 34), (52, 72), (56, 124), (40, 190)], 6)), PAPER, 5) + ink(([(30, 14), (42, 12), (50, 24)], 3.5, 'both'), ([(58, 78), (66, 82), (76, 78)], 3.5, 'both')), thumb)
    phone_ = screen(banner=PAPER) + g(rect(-46, -68, 92, 50, SPOT, 3) + ink(([(38, -52), (2, -52)], 7, 'flat'), ([(38, -38), (14, -38)], 5, 'flat')) + circ(-26, -43, 13, PAPER, 3), p.pop(q, (0, -43)))
    out += g(palm + phone_ + grip + hand, at=f'translate({n(x)} {n(y)}) rotate(5)')
    bx, by = cx + 50, cy - 102
    out += g(bubble(bx, by, 82, 36, (cx + 146, cy - 40)) + text('CAN THIS\nBE YELLOW?', bx, by - 5, 22), p.pop(t + .4, (bx + 60, by + 30)))
    w = width('APPROVED!', 40, 'hit', 1.5)
    stamp = rect(-w / 2 - 14, -30, w + 28, 56, PAPER, 0, 4) + rect(-w / 2 - 14, -30, w + 28, 56, 'none', 6, 4) + rect(-w / 2 - 7, -23, w + 14, 42, 'none', 2.5, 2) + text('APPROVED!', 0, 13, 40, 'hit', track=1.5)
    return out + g(g(stamp, at=f'translate({n(cx - 8)} {n(cy + 62)}) rotate(-12)'), p.slam(q + .65, (cx - 8, cy + 62), 2.8, 12))


def measure(p, pts, cx, cy, t):
    out = shape(poly(pts), INK) + ink(*[([(cx - 160, cy - 120 + i * 34), (cx + 170, cy - 120 + i * 34)], 1.6, 'flat', 2) for i in range(8)], fill='#4a4a4a')
    tops = (52, 40, 66, 58, 92, 118, 150)
    base = cy + 108
    for i, h in enumerate(tops):
        x, q = cx - 72 + i * 28, t + .3 + i * .14
        up = p.track([(0, 'transform:scaleY(0)'), (q, 'transform:scaleY(0)'), (q + .2, 'transform:scaleY(1.08)'), (q + .3, 'transform:scaleY(1)'), (T, 'transform:scaleY(1)')], origin=(x, base))
        out += g(rect(x - 10, base - h, 20, h, SPOT if i > 3 else '#8a8a8a', 0), up)
    pts_ = [(cx - 72 + i * 28, base - h - 16) for i, h in enumerate(tops)]
    line = ink((curve(pts_, 4), 6, 'flat'), fill=PAPER) + shape(poly([(pts_[-1][0] + 14, pts_[-1][1] - 22), (pts_[-1][0] + 8, pts_[-1][1] + 10), (pts_[-1][0] - 16, pts_[-1][1] - 10)]), PAPER)
    out += g(line, p.pop(t + 1.5, pts_[0]))
    him = f'translate({n(cx - 86)} {n(cy + 62)}) scale(.62)'
    halo = ''.join(f'<path d="{blob(q)}" fill="{PAPER}" stroke="{PAPER}" stroke-width="20" stroke-linejoin="round"/>' for q in (RIM + EDGE, SKIN))
    out += g(g(g(halo, at=f'scale({K}) translate({-CX} {-CY})') + bust(p, 'dev', 'doubt', -.6), at=him), p.slide(t + .1, -200, 30))
    return out + g(caption('THEN I WATCH\nTHE NUMBERS.', pts[0][0] + 18, pts[0][1] + 14, 20, PAPER, INK, anchor='start'), p.pop(t + .35, (cx - 60, cy - 110)))


def improve(p, pts, cx, cy, t):
    """The store keeps growing. These three are pages Karim really built."""
    out = shape(poly(pts), PAPER) + p.boil([focus(cx, cy, 130, 460, 80, k, .028) for k in (71, 72)], 1)
    out += g(g(share(p, 'window', window), at=f'translate({n(cx)} {n(cy + 10)}) rotate(-3) scale(1.04)'), p.slam(t + .1, (cx, cy), 1.3, 3))
    for i, (w, x, y, r_) in enumerate((('+ GALLERY', 48, -44, 5), ('+ CALCULATOR', -30, 4, -5), ('+ BUNDLES', 34, 52, 4))):
        q, ww = t + .7 + i * .45, width(w, 27, 'hit', 1)
        b = rect(-ww / 2 - 7, -17, ww + 24, 40, INK, r=3) + rect(-ww / 2 - 12, -22, ww + 24, 40, SPOT if i != 1 else PAPER, 4, 3) + text(w, 0, 8, 27, 'hit', track=1)
        out += g(g(b, at=f'translate({n(cx + x)} {n(cy + y + 10)}) rotate({r_})'), p.slam(q, (cx + x, cy + y), 2.6, -10))
    return out + sfx(p, 'LEVEL UP!', cx + 4, cy - 82, 54, t + 2.2, SPOT, -7)


def tab(p, pts, no, name, t):
    """Which step of the ten this is."""
    x1, y1 = pts[2][0] + 1, pts[2][1] - 40
    w = width(name, 21, 'hit', 1) + 22
    b = 40 if no > 9 else 32
    lean = lambda x, ww, f: shape(poly([(x + 4, y1), (x + ww + 4, y1), (x + ww, y1 + 31), (x, y1 + 31)]), f, 3.5)
    x0 = x1 - w - b - 10
    return g(lean(x0 + b, w, INK) + lean(x0, b, SPOT) + text(str(no), x0 + b / 2 + 2, y1 + 24, 24, 'hit') + text(name, x0 + b + w / 2 + 2, y1 + 23, 21, 'hit', fill=PAPER, track=1), p.pop(t + .15, (x1, y1 + 30)))


def turn(p, x, y, w, h):
    """The page turns to white, and the next one is drawn on it."""
    s = 'transform:translateX({}px)'.format
    st = [(0, s(-w - 60)), (.02, s(-w - 60))]
    for q in TURNS:
        st += [(q - .5, s(-w - 60)), (q - .16, s(0)), (q, s(0))]
        if q < p.T:
            st += [(q + .01, s(-w - 60))]
    lead = [(x + w + 40, y - 10), (x + w, y + h + 10), (x - 20, y + h + 10), (x - 20, y - 10)]
    return g(shape(poly(lead), PAPER, 6), p.track(st, rest=s(-w - 60)))


def wide():
    p = Page(1000, 640, DESC, T, 1.5)
    p.add(rect(1, 1, 998, 638, PAPER, 0, 10))
    p.add(g(cells(p, [[(388, 14), (656, 14), (629, 306), (354, 306)], [(14, 14), (376, 14), (342, 306), (14, 306)],
                      [(341, 318), (628, 318), (600, 626), (301, 626)], [(14, 318), (329, 318), (289, 626), (14, 626)]]), extra=p.clip('M0 0H662L604 640H0z')))
    p.add(title(p, [(669, 14), (986, 14), (986, 626), (612, 626)], 826, 214, 1.0, 458, 634, 982, 69))
    p.save('../cover.svg')


def small():
    p = Page(620, 1100, DESC, T, 1.5)
    p.add(rect(1, 1, 618, 1098, PAPER, 0, 10))
    p.add(g(cells(p, [[(338, 486), (606, 486), (606, 778), (308, 778)], [(14, 486), (326, 486), (296, 778), (14, 778)],
                      [(332, 790), (606, 790), (606, 1086), (302, 1086)], [(14, 790), (320, 790), (290, 1086), (14, 1086)]]), extra=p.clip('M0 480H620V1100H0z')))
    p.add(title(p, [(14, 14), (606, 14), (606, 474), (14, 474)], 310, 148, .84, 300, 14, 606, 84))
    p.save('../cover-small.svg')


def cells(p, polys):
    a, b, c, d = polys
    mid = [(sum(x for x, _ in q) / 4, sum(y for _, y in q) / 4) for q in polys]
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = mid
    note = caption('FIRST, I WRITE\nTHE SPEC.', b[1][0] - 18, b[0][1] + 12, 21, anchor='end')
    pages = [[(listen(p, a, ax, ay, PLAN[0]), 1, 'LISTEN'), (spec(p, b, bx - 14, by + 20, PLAN[1], .76) + note, 2, 'SPEC'), (design(p, c, cx, cy, PLAN[2]), 3, 'DESIGN'),
              (ask(p, d, dx + 78, dy + 34, dx - 52, dy - 84, PLAN[3]), 0, '')],
             [(answer(p, a, ax - 24, ay + 32, ax + 74, ay - 92, BUILD[0], .92), 0, ''), (build(p, b, bx, by, BUILD[1]), 4, 'BUILD'), (test(p, c, cx, cy, BUILD[2]), 5, 'TEST'), (fix(p, d, dx, dy, BUILD[3]), 6, 'FIX')],
             [(review(p, a, ax, ay, GROW[0]), 7, 'REVIEW'), (store(p, b, bx, by - 2, GROW[1], .96), 8, 'LAUNCH'), (measure(p, c, cx, cy, GROW[2]), 9, 'MEASURE'), (improve(p, d, dx, dy, GROW[3]), 10, 'IMPROVE')]]
    out = ''.join(shape(poly(q), 'none', 2, '#d9d9d9') for q in polys)  # pencil layout under the ink
    for page, times, start, end in zip(pages, (PLAN, BUILD, GROW), (0,) + TURNS, TURNS):
        inner = ''
        for (_, no, name), (mx, my) in zip(page, mid):       # what is still to come, in pencil
            inner += text(str(no or '?'), mx, my + 26, 120, 'hit', fill='#e2e2e2') + (text(name, mx - 4, my + 64, 30, 'hit', fill='#d2d2d2', track=2) if no else '')
        for (art, no, name), pts, (mx, my), t in zip(page, polys, mid, times):
            z = 'transform:scale({})'.format
            push = p.track([(0, z(1.22)), (t, z(1.22)), (t + .3, z(1)), (p.T, z(1))], origin=(mx, my))
            inner += p.panel(pts, g(art, push) + (tab(p, pts, no, name, t) if no else ''), p.appear(t))
        out += g(inner, p.appear(start, end if end < p.T else None))
    xs, ys = [x for q in polys for x, _ in q], [y for q in polys for _, y in q]
    return out + turn(p, min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))


DESC = ('A manga page that reads right to left. Cover: Karim Ehab, technical product manager and Salla and Zid theme developer, drawn as one person split into two: '
        'suit and tie on one side, headphones and hoodie on the other. Beside it, the journey of a store in ten steps. Listen: I need a store. Spec: a pen fills in the page. '
        'Design: every screen is sketched, then inked. He asks, so who builds this? Also me. Build: code turns into a storefront, piece by piece. Test: a bug crawls out. Fix: the pen pins it down. '
        'Review: the client asks for a change and approves. Launch: the store goes live. Measure: he watches the numbers. Improve: a gallery, a calculator and bundles are added.')

if __name__ == '__main__':
    wide()
    small()
