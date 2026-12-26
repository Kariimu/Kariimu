"""After the battle: stock sync was only chapter one. One product goes through the whole system, station by station.
Reads right to left. Every station carries Karim's tag: he wrote the spec, and he tested it. The team built it."""
from cover import bug, caption, sfx, tab, tick
from hero import *
from side import figure, shots

T = 40
PLAN, LIST, STOCK, ORDERS, PICK, SHIP, TEST, HOUSE = 0, 4.8, 9.8, 14.6, 19.2, 24.2, 29.0, 33.8
CHANNELS = ('SALLA', 'ZID', 'NOON', 'AMAZON', 'TRENDYOL')
ROOMS = ('LISTING', 'STOCK', 'ORDERS', 'WAREHOUSE', 'SHIPPING', 'TESTING')
GREY = '#3a3a3a'
put = lambda art, x, y, k=1, r=0: g(art, at=f'translate({n(x)} {n(y)})' + (f' rotate({r})' if r else '') + (f' scale({k})' if k != 1 else ''))
move = 'transform:translate({}px,{}px) rotate({}deg)'.format


# ---------- props ----------
def bell():
    """The product: one kettlebell, centred, about 90 by 110."""
    return (shape('M-26-12L-32-44Q-34-62-14-62H14Q34-62 32-44L26-12H13L18-42Q19-49 11-49H-11Q-19-49-18-42L-13-12z', INK, 4, PAPER) + circ(0, 14, 42, INK, 4, 38, PAPER)
            + circ(0, 16, 19, SPOT, 0) + ink(([(-30, 4), (-22, -10), (-8, -17)], 5, 'both'), fill=PAPER))


def bars(w, h, seed=4):
    """A barcode."""
    rnd, x, out = random.Random(seed), -w / 2, ''
    while x < w / 2 - 3:
        b = rnd.choice((2, 3, 5))
        out += rect(x, -h / 2, min(b, w / 2 - x), h, INK)
        x += b + rnd.choice((2.5, 3.5))
    return out


def box(w=120, h=96, code=True):
    out = rect(-w / 2 + 6, -h / 2 + 7, w, h, INK) + rect(-w / 2, -h / 2, w, h, PAPER, 4.5) + rect(-w / 2, -h / 2, w, h, 'url(#t1)') + rect(-9, -h / 2 + 2, 18, 24, SPOT, 3)
    return out + (rect(-37, -4, 74, 40, PAPER, 3) + g(bars(60, 26), at='translate(0 16)') if code else '')


def sign(name, body, w=112, h=104, fill=PAPER):
    return rect(-w / 2 + 6, -h / 2 + 7, w, h, INK) + rect(-w / 2, -h / 2, w, h, fill, 4) + rect(-w / 2, -h / 2, w, 28, INK) + text(name, 0, -h / 2 + 21, 20, 'hit', fill=PAPER, track=.8) + body


def slip(name, w=126, h=158):
    """One order."""
    return sign(name, ''.join(rect(-w / 2 + 14, -h / 2 + 44 + i * 18, (84, 62, 74)[i], 7, INK, r=3) for i in range(3)) + put(bell(), w / 2 - 30, h / 2 - 32, .42) + text('ORDER', -w / 2 + 14, h / 2 - 16, 21, 'hit', 'start'), w, h)


def scanner():
    """A barcode gun pointing left; the lens is at the origin."""
    arm = solid([([(96, 74), (150, 118), (230, 170)], 25, 33)], INK, 5)
    gun = shape('M4-22H78Q104-22 108 2L104 20H72L88 92Q88 102 78 102H56Q46 102 44 92L34 22H4z', INK, 5, PAPER) + rect(-6, -26, 14, 52, SPOT, 4, 3) + shape('M34 30Q20 34 24 50L38 48z', SPOT, 3) + ink(([(24, -10), (74, -10)], 5, 'both'), fill=PAPER)
    hand = ''.join(shape(stroke([(94, 38 + i * 17), (66, 36 + i * 17), (42, 42 + i * 17)], 17, 'flat'), PAPER, 4) + circ(42, 42 + i * 17, 8.5, PAPER, 4) + rect(44, 34 + i * 17, 12, 14, PAPER) for i in range(3)) + shape(blob([(82, 26), (108, 34), (120, 62), (112, 92), (88, 90), (80, 60)]), PAPER, 4.5)
    return arm + gun + hand


def truck():
    """Heading left, wheels on y = 0, about 330 long."""
    wheel = circ(0, 0, 27, INK, 4, stroke=PAPER) + circ(0, 0, 11, PAPER) + circ(0, 0, 4, INK)
    return (rect(-70, -160, 240, 142, PAPER, 5, 4) + rect(-70, -160, 240, 142, 'url(#t1)') + rect(-70, -52, 240, 14, SPOT, 3) + put(circ(0, 0, 52, PAPER, 4) + put(bell(), 0, 2, .66), 50, -104)
            + shape('M-76-18V-118H-122Q-136-118-144-102L-158-70L-172-62V-18z', SPOT, 5) + shape('M-90-106H-118Q-126-106-131-96L-142-70H-90z', PAPER, 4) + ink(([(-120, -98), (-130, -76)], 4, 'both'), ([(-104, -98), (-116, -76)], 4, 'both'))
            + rect(-178, -30, 26, 14, INK, r=3) + circ(-165, -48, 6, PAPER, 3) + put(wheel, -118, -10) + put(wheel, 108, -10))


def shelf_rows(cols, rows, w, h, gone=None):
    """A rack full of kettlebells. Returns the rack without the ones in gone."""
    out, cw, ch = '', w / cols, h / rows
    for r_ in range(rows):
        out += ''.join(put(bell(), -w / 2 + cw * (c + .5), -h / 2 + ch * (r_ + .5) + 2, min(cw / 106, ch / 128)) for c in range(cols) if (c, r_) != gone) + rect(-w / 2 - 8, -h / 2 + ch * (r_ + 1) - 9, w + 16, 10, SPOT, 3.5)
    return ''.join(rect(s * (w / 2 + 3) - 6, -h / 2 - 12, 12, h + 26, INK, 3, stroke=PAPER) for s in (-1, 1)) + out


# ---------- what every station carries ----------
def words(p, L, t, a, b, tb, c1=PAPER, c2=SPOT, col=INK):
    """First line top right, the answer to it top left."""
    f, W = L['f'], L['W']
    y2 = 34 if L['big'] else 48 + f * 1.12 * (a.count('\n') + 1) + 22
    return (g(caption(a, W - 34, 34, f, c1, INK, 12, 'end'), p.pop(t + .3, (W - 120, 60))) + g(caption(b, 34, y2, f, c2, col, 12, 'start'), p.pop(tb, (120, y2 + 26))))


def station(p, L, no, name, t, done):
    """Number and name on the right. On the left, the tag: spec first, test last."""
    W, H, k = L['W'], L['H'], L['tag']
    box_ = lambda y: rect(12, y, 22, 22, PAPER, 3.5, 3)
    tag_ = (rect(6, 7, 142, 74, INK) + rect(0, 0, 142, 74, PAPER, 4, 3) + box_(10) + box_(42) + text('MY SPEC', 44, 30, 23, 'hit', 'start', track=.6) + text('TESTED', 44, 62, 23, 'hit', 'start', track=.6)
            + g(tick(23, 20, 1.15), p.pop(t + .7, (23, 20))) + g(rect(38, 40, 92, 28, SPOT) + text('TESTED', 44, 62, 23, 'hit', 'start', track=.6) + tick(23, 52, 1.15), p.slam(done, (70, 52), 1.9, -6)))
    corner = (W - 14, H - 14)
    return (g(tab(p, [(0, 0), (0, 0), corner], no, name, t), at=f'translate({corner[0]} {corner[1]}) scale({k}) translate({-corner[0]} {-corner[1]})')
            + put(tag_, 30, H - 30 - 74 * k, k))


def ground(L, fill=PAPER, tone='url(#t1)'):
    return rect(0, 0, L['W'], L['H'], fill) + (rect(0, 0, L['W'], L['H'], tone) if tone else '')


# ---------- the shots ----------
def frame(x, y, w, h, cols):
    """The house: a roof and six rooms, numbered from the top right."""
    rows = 6 // cols
    cw, ch = w / cols, h / rows
    return [(x + w - cw * (i % cols + 1), y + ch * (i // cols), cw, ch) for i in range(6)]


def draw_line(p, d, a, b, w=4.5, c=PAPER):
    """A line that is drawn while you watch."""
    s = 'stroke-dashoffset:{}'.format
    return g(f'<path d="{d}" pathLength="1" stroke-dasharray="1" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>', p.track([(0, s(1)), (a, s(1)), (b, s(0)), (p.T, s(0))], 'ease-in-out'))


def plan(p, L):
    W, H, big = L['W'], L['H'], L['big']
    out = rect(0, 0, W, H, INK) + ''.join(rect(i * 26, 0, 1.2, H, '#2e2e2e') + rect(0, i * 26, W, 1.2, '#2e2e2e') for i in range(40))
    x, y, w, h = (52, 200, 470, 262) if big else (56, 226, 508, 236)
    cols = 3
    cells = frame(x, y, w, h, cols)
    out += draw_line(p, f'M{x} {y}L{x + w * .5} {y - 54}L{x + w} {y}', 1.5, 2.0, 6, SPOT) + draw_line(p, f'M{x + w} {y}V{y + h}H{x}V{y}z', .9, 1.6, 6)
    out += draw_line(p, f'M{x + w} {y + h / 2}H{x}', 2.0, 2.3) + ''.join(draw_line(p, f'M{x + w * i / 3:.0f} {y}V{y + h}', 2.2 + .2 * (2 - i), 2.5 + .2 * (2 - i)) for i in (2, 1))
    for i, (a, b, cw, ch) in enumerate(cells):
        out += g(text(ROOMS[i], a + cw / 2, b + ch / 2 + 9, 25 if big else 29, 'hit', fill=SPOT if i == 1 else PAPER, track=.8), p.pop(2.5 + i * .2, (a + cw / 2, b + ch / 2)))
    s = 'transform:translate({}px,{}px)'.format
    way = [(0, s(x + w, y)), (.9, s(x + w, y)), (1.1, s(x + w, y + h)), (1.4, s(x, y + h)), (1.6, s(x, y)), (1.78, s(x + w * .5, y - 54)), (2.0, s(x + w, y)), (2.15, s(x + w * .6, y + h / 2)), (2.4, s(x + w * .5, y + 20))]
    way += [(2.5 + i * .2, s(n(a + cw * .8), n(b + ch * .7))) for i, (a, b, cw, ch) in enumerate(cells)] + [(4.1, s(x + w * .4, H + 220)), (p.T, s(x + w * .4, H + 220))]
    side = [(604, 0), (W, 0), (W, H), (536, H)] if big else [(0, 524), (W, 488), (W, H), (0, H)]
    cx, cy, k = (796, 236, .9) if big else (164, 648, .66)
    him = g(shape(poly(side), SPOT) + p.boil([focus(cx, cy, 165 * k, 760, 74, q, .024) for q in (4, 12)], 1) + put(bust(p, 'pm', 'keen', -1), cx, cy, k), extra=p.clip(poly(side)))
    a, b = side[:2] if not big else (side[0], side[3])
    out += him + f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{PAPER}" stroke-width="9"/>' + g(put(PEN, 0, 0, .95), p.track(way, 'ease-in-out'))
    f = L['f']
    say = g(caption('STOCK SYNC WAS\nONLY CHAPTER ONE.', 34, 34, f, PAPER, INK, 12, 'start'), p.pop(.25, (150, 60)))
    say += g(caption('NOW, THE WHOLE\nWAREHOUSE.', W - 34, H - 98 if big else H - 170, f, INK, PAPER, 12, 'end'), p.pop(2.9, (W - 150, H - 70)))
    return out, say


def listing(p, L):
    t, big = LIST, L['big']
    cx, cy, k = (770, 292, 1.12) if big else (310, 306, .84)
    out = ground(L) + p.boil([focus(cx, cy, 190, 1000, 80, q, .02) for q in (21, 22)], 1)
    rows = ''
    for i, w in enumerate((104, 128, 82)):                   # the product page, written once
        z = 'transform:scaleX({})'.format
        rows += g(rect(72 - w, 62 + i * 20, w, 9, INK, r=4), p.track([(0, z(0)), (t + .9 + i * .3, z(0)), (t + 1.15 + i * .3, z(1)), (T, z(1))], origin=(72, 66)))
    card = rect(-86, -128, 188, 266, INK) + rect(-94, -138, 188, 266, PAPER, 5, 4) + rect(-78, -122, 156, 164, SPOT, 4) + put(bell(), 0, -34, 1.24) + rows
    out += g(put(card, cx, cy, k, 3), p.slam(t + .1, (cx, cy), 1.6, 6))
    at = ((520, 190), (330, 178), (140, 190), (462, 340), (278, 344)) if big else ((506, 474), (310, 468), (114, 474), (412, 582), (216, 582))
    for i, (x, y) in enumerate(at):
        q, dx, dy = t + 2.2 + i * .2, cx - x, cy - y
        o = 'opacity:{};transform:translate({}px,{}px) rotate({}deg) scale({})'.format
        fly = p.track([(0, o(0, dx, dy, 30, .4)), (q, o(0, dx, dy, 30, .4)), (q + .02, o(1, dx, dy, 30, .4)), (q + .34, o(1, -dx * .03, -dy * .03, -3, 1.06)), (q + .46, o(1, 0, 0, 0, 1)), (T, o(1, 0, 0, 0, 1))], 'ease-out', origin=(x, y))
        out += g(put(sign(CHANNELS[i], put(bell(), 0, 18, .62), 132 if big else 146, 112), x, y, 1.12 if big else 1, (-4, 3, -3, 4, -4)[i]), fly)
    return out, words(p, L, t, 'WRITE IT ONCE.', 'SELL IT EVERYWHERE.', t + 2.3) + station(p, L, 1, 'LISTING', t, t + 3.7)


def stock(p, L):
    t, big = STOCK, L['big']
    q = t + 1.7
    cx, cy, w, h = (738, 300, 380, 300) if big else (310, 328, 400, 234)
    out = ground(L, INK, None) + rush(0, 40, L['W'], L['H'] - 80, 30, 5, 0, '#333', 8)
    out += put(shelf_rows(4, 3, w, h, (0, 1)), cx, cy)
    k, bx, by = min(w / 4 / 106, h / 3 / 128), cx - w / 2 + w / 8, cy + 2
    go = p.track([(0, move(0, 0, 0)), (q - .3, move(0, 0, 0)), (q - .15, move(6, -8, 8)), (q + .35, move(-190 if big else -150, -30 if big else 60, -40)), (q + .8, move(-640, 240, -160)), (T, move(-640, 240, -160))], 'ease-in')
    out += g(put(bell(), bx, by, k), go)
    at = ((470, 168), (330, 156), (190, 168), (400, 306), (260, 306)) if big else ((506, 504), (310, 498), (114, 504), (412, 594), (208, 594))
    for i, (x, y) in enumerate(at):                          # five numbers, one change
        num = lambda v, c: sign(CHANNELS[i], text(v, 0, 40, 60, 'hit', slant=.08), 122 if big else 140, 116, c)
        out += put(g(num('12', PAPER), p.appear(0, q + .5)) + g(num('11', SPOT), p.slam(q + .5, (0, 0), 1.35, 3)), x, y, 1.06 if big else .8)
    return out, words(p, L, t, 'ONE LEAVES\nTHE SHELF.', 'FIVE CHANNELS KNOW.', q + .8) + station(p, L, 2, 'STOCK', t, t + 3.6)


def orders(p, L):
    t, big = ORDERS, L['big']
    q = t + 1.7
    out = ground(L, SPOT, None) + focus(L['W'] / 2, L['H'] * .54, 250, 1100, 90, 9, .022)
    at = [(846 - i * 173, 286) for i in range(5)] if big else [(506, 322), (310, 322), (114, 322), (408, 528), (212, 528)]
    wild = [(-120, -60, 38), (90, 90, -52), (-60, -110, 74), (150, 60, -24), (60, -80, 48)]
    belt = rect(0, 392, L['W'], 16, INK) if big else rect(0, 420, L['W'], 14, INK) + rect(0, 626, L['W'], 14, INK)
    out += g(belt, p.pop(q, (L['W'] / 2, 400)))
    for i, ((x, y), (dx, dy, r_)) in enumerate(zip(at, wild)):
        a = t + .15 + i * .16
        o = 'opacity:{};transform:translate({}px,{}px) rotate({}deg)'.format
        k = q + (i * .16)
        fall = p.track([(0, o(0, dx, dy - 420, r_ * 3)), (a, o(0, dx, dy - 420, r_ * 3)), (a + .02, o(1, dx, dy - 420, r_ * 3)), (a + .5, o(1, dx, dy, r_)), (k, o(1, dx * .9, dy + 12, r_ * .8)), (k + .2, o(1, 0, 6, -2)), (k + .3, o(1, 0, 0, 0)), (T, o(1, 0, 0, 0))], origin=(x, y))
        out += g(put(slip(CHANNELS[i]), x, y, 1.16 if big else 1.18), fall) + g(circ(x, y - 116, 22, PAPER, 4.5) + text(str(i + 1), x, y - 107, 26, 'hit'), p.pop(q + 1.15 + i * .12, (x, y - 116)))
    return out, words(p, L, t, 'FIVE INBOXES?', 'ONE QUEUE.', q + 1.0, PAPER, INK, PAPER) + station(p, L, 3, 'ORDERS', t, t + 3.4)


def pick(p, L):
    t, big = PICK, L['big']
    q = t + 2.5                                              # when the right one is found
    out = ground(L) + rush(0, 90, L['W'], L['H'] - 200, 26, 11, 0, INK, 5)
    at = ((524, 300), (336, 300), (148, 300)) if big else ((490, 342), (310, 342), (130, 342))
    sx, sy, sk = (700, 250, 1.12) if big else (420, 504, 1.0)
    bk, by = (1.42, 368) if big else (1.36, 407)
    out += rect(0, by, L['W'], 16, SPOT, 4)
    # the light glides from box to box: no blinking
    ang = lambda x, y: math.degrees(math.atan2(y + 22 - sy, x - sx))
    s = 'transform:rotate({}deg)'.format
    base = ang(*at[1])
    d = math.hypot(at[1][0] - sx, at[1][1] + 22 - sy)
    aim = lambda i: f'transform:rotate({n(ang(*at[i]) - base)}deg) scale({math.hypot(at[i][0] - sx, at[i][1] + 22 - sy) / d:.2f})'
    turn = p.track([(0, aim(0)), (t + 1.0, aim(0)), (t + 1.5, aim(2)), (t + 1.8, aim(2)), (q - .1, aim(1)), (T, aim(1))], 'ease-in-out', origin=(sx, sy))
    for i, (x, y) in enumerate(at):
        lift = p.track([(0, move(0, 0, 0)), (q, move(0, 0, 0)), (q + .16, move(0, -26, -3)), (q + .4, move(0, -14, 0)), (T, move(0, -14, 0))], origin=(x, y))
        art = put(box(), x, y, bk)
        out += g(art, lift) if i == 1 else art
    a = math.radians(base)
    tip = lambda r_, w: (sx + math.cos(a) * r_ - math.sin(a) * w, sy + math.sin(a) * r_ + math.cos(a) * w)
    out += g(g(shape(poly([tip(6, -4), tip(d + 10, -40), tip(d + 10, 40), tip(6, 4)]), SPOT, extra=' opacity=".62"') + shape(poly([tip(6, -2), tip(d + 10, -3), tip(d + 10, 3), tip(6, 2)]), INK), turn), p.appear(t + .8))
    hold = p.track([(0, s(n(ang(*at[0]) - base + 8))), (t + 1.0, s(n((ang(*at[0]) - base) * .5))), (t + 1.5, s(n((ang(*at[2]) - base) * .5))), (t + 1.8, s(n((ang(*at[2]) - base) * .5))), (q - .1, s(0)), (T, s(0))], 'ease-in-out', origin=(sx, sy))
    out += g(put(scanner(), sx, sy, sk, 0 if big else 38), hold)
    x, y = at[1]
    ok = g(circ(x + 74, y - 74, 34, SPOT, 5) + tick(x + 72, y - 72, 2), p.slam(q + .25, (x + 74, y - 74), 2.2, 12))
    return out + ok, words(p, L, t, 'THREE BOXES.\nWHICH ONE?', 'THE BARCODE KNOWS.', q + .9) + sfx(p, 'BEEP!', *((250, 160, 78) if big else (170, 580, 92)), q + .05, SPOT) + station(p, L, 4, 'WAREHOUSE', t, t + 3.9)


def ship(p, L):
    t, big, W, H = SHIP, L['big'], L['W'], L['H']
    q = t + 2.1                                              # cut from the packing table to the road
    cx, cy = (560, 290) if big else (310, 400)
    a = ground(L, SPOT, None) + focus(cx, cy, 190, 1000, 84, 31, .024) + put(box(150, 118, False), cx, cy, 1.9 if big else 2.1, -3)
    lab = rect(-66, -44, 132, 88, PAPER, 4, 3) + text('SHIP TO', -54, -20, 19, 'hit', 'start') + rect(-54, -10, 70, 6, INK, r=3) + rect(-54, 2, 50, 6, INK, r=3) + put(bars(104, 20, 9), 0, 26) + put(bell(), 44, -14, .3)
    a += g(put(lab, cx, cy + 34, 1.42, 4), p.slam(t + .75, (cx, cy + 30), 2.8, 18))
    road = H * .77 if big else H * .70
    b = ground(L) + rect(0, road, W, H, INK) + rush(0, 120, W, road - 130, 40, 17, 0, INK, 8) + ''.join(rect(i * 170 - 30, road + 34, 90, 9, SPOT) for i in range(7))
    s = 'transform:translateX({}px)'.format
    go = p.track([(0, s(W * .8)), (q, s(W * .8)), (q + .55, s(0)), (q + 1.8, s(-30)), (q + 2.35, s(-W * 1.1)), (T, s(-W * 1.1))], 'ease-in-out')
    jog = p.loop(.6, [(0, 'transform:translateY(0)'), (.5, 'transform:translateY(-4px)'), (1, 'transform:translateY(0)')])
    dust = ''.join(circ(a, b, c, PAPER, 4) for a, b, c in ((262, -10, 8), (240, -18, 13), (194, -16, 17), (216, -14, 21)))
    b += g(g(put(g(truck(), jog) + dust, W * .5 - (20 if big else 14), road - 14, 1.42 if big else 1.18), ''), go)
    out = g(a, p.appear(0, q)) + g(b, p.appear(q))
    sf = g(sfx(p, 'THUNK!', *((800, 216, 84) if big else (430, 262, 92)), t + .82, PAPER, 8), p.appear(0, q)) + g(sfx(p, 'VROOM!', *((770, 168, 82) if big else (400, 300, 96)), q + .5, SPOT, -6))
    return out, words(p, L, t, 'PACKED. LABELLED.', 'GONE.', q + 1.5) + sf + station(p, L, 5, 'SHIPPING', t, t + 3.7)


def test(p, L):
    """His other half of the job: try to break it, then try again."""
    t, big, W, H = TEST, L['big'], L['W'], L['H']
    cx, cy, k = (770, 286, .92) if big else (164, 664, .68)
    side = [(588, 0), (W, 0), (W, H), (540, H)] if big else [(0, 536), (W, 512), (W, H), (0, H)]
    out = ground(L) + g(shape(poly(side), SPOT) + p.boil([focus(cx, cy, 160 * k, 700, 74, q, .024) for q in (6, 15)], 1) + g(put(bust(p, 'dev', 'fierce', -2), cx, cy, k), p.appear(0, t + 3.1)) + g(put(bust(p, 'dev', 'keen', -2), cx, cy, k), p.appear(t + 3.1)), extra=p.clip(poly(side)))
    a, b = (side[0], side[3]) if big else side[:2]
    out += f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{INK}" stroke-width="8"/>'
    x, y, w, z = (110, 82, 390, 62) if big else (90, 148, 440, 62)
    out += rect(x + 9, y + 10, w, z * 5 + 28, INK) + rect(x, y, w, z * 5 + 28, PAPER, 5, 4) + rect(x + w / 2 - 50, y - 16, 100, 28, INK, r=6)
    for i, name in enumerate(ROOMS[:5]):
        yy, q = y + 26 + i * z, t + .6 + i * .32
        out += rect(x + 22, yy, 40, 40, PAPER, 4.5, 3) + text(name, x + 82, yy + 34, 38, 'hit', 'start', track=1)
        if i == 2:                                           # this one fails first
            no = rect(x + 14, yy - 7, w - 28, 54, INK, r=3) + rect(x + 22, yy, 40, 40, INK, 4, 3, SPOT) + ink(([(x + 30, yy + 8), (x + 54, yy + 32)], 8, 'flat'), ([(x + 54, yy + 8), (x + 30, yy + 32)], 8, 'flat'), fill=SPOT) + text(name, x + 82, yy + 34, 38, 'hit', 'start', SPOT, track=1) + circ(x + w - 52, yy + 20, 31, SPOT, 4) + put(bug(), x + w - 52, yy + 23, .46, 24)
            out += g(g(no, p.pop(q, (x + 42, yy + 20))), p.appear(0, t + 2.95)) + g(rect(x + 80, yy - 1, width(name, 38, 'hit', 1) + 6, 42, SPOT) + text(name, x + 82, yy + 34, 38, 'hit', 'start', track=1), p.appear(t + 2.95))
            q = t + 3.0
        out += g(tick(x + 42, yy + 21, 2), p.slam(q, (x + 42, yy + 20), 2, 6))
    f = L['f']
    say = g(caption('THEN I TRY\nTO BREAK IT.', W - 34, 34, f, PAPER, INK, 12, 'end'), p.pop(t + .3, (W - 120, 60)))
    say += g(caption('FIX. TEST AGAIN.', 34 if big else W - 34, H - 72 if big else H - 130, f, INK, PAPER, 12, 'start' if big else 'end'), p.pop(t + 2.3, (160, H - 50)))
    return out, say


# ---------- the whole house ----------
def rooms(p):
    """Each station again, small and all at once. Origin at the centre of the floor area, about 250 by 110."""
    s = 'transform:translate({}px,{}px)'.format
    bob = lambda d, i: p.loop(d, [(0, s(0, 0)), (.5, s(0, -6)), (1, s(0, 0))], delay=-.4 * i)
    a = put(rect(-40, -52, 80, 104, PAPER, 4, 3) + rect(-32, -44, 64, 58, SPOT, 3) + put(bell(), 0, -14, .46) + rect(-26, 24, 58, 7, INK, r=3) + rect(-6, 38, 38, 7, INK, r=3), 78, 0) + ''.join(g(put(rect(-20, -20, 40, 40, PAPER, 3.5, 3) + put(bell(), 0, 1, .3), 6 - (i % 3) * 50, -26 + (i // 3) * 50 + 0), bob(2.4, i)) for i in range(5))
    b = put(shelf_rows(4, 2, 150, 104), 40, -2) + put(sign('ALL', text('11', 0, 27, 42, 'hit', slant=.08), 72, 84, SPOT), -86, 0)
    line = p.loop(2.4, [(0, s(0, 0)), (1, s(-62, 0))], ease='linear')
    c = rect(-170, 42, 340, 9, INK) + g(''.join(put(rect(-24, -32, 48, 64, PAPER, 3.5, 2) + rect(-24, -32, 48, 14, INK) + rect(-15, -8, 30, 6, INK, r=3) + rect(-15, 5, 20, 6, INK, r=3), 186 - i * 62, 8) for i in range(6)), line)
    man = figure([([(0, 0), (-10, 26), (-8, 52)], 13, 'flat'), ([(0, 0), (12, 24), (16, 52)], 13, 'flat'), ([(0, 2), (2, -36)], 22, 'flat'), ([(0, -32), (-20, -22), (-36, -30)], 9, 'flat')], (0, -54), 11)
    d = ''.join(put(box(), -92 + i * 58, 24 - (i == 0) * 0, .46) for i in range(2)) + put(box(), -64, -22, .46) + shape('M38-16L-46-40V2z', SPOT, extra=' opacity=".75"') + rect(36, -22, 20, 13, INK, 3, 2, PAPER) + put(man, 86, 12, .82)
    roll = p.loop(3.2, [(0, s(0, 0)), (.5, s(-14, 0)), (1, s(0, 0))])
    e = rect(-170, 46, 340, 9, INK) + g(put(truck(), -14, 38, .54), roll) + put(box(), 128, 22, .46)
    return a, b, c, d, e


def house(p, L):
    t, big, W, H = HOUSE, L['big'], L['W'], L['H']
    x, y, w, h, cols = (62, 128, 876, 300, 3) if big else (38, 178, 544, 486, 2)
    bg = ground(L, INK, None) + ''.join(circ(q, r_, 2.2, PAPER) for q, r_ in ((60, 60), (150, 34), (220, 96), (W - 240, 40), (W - 60, 150), (40, 130)))
    bg += focus(W / 2, y + h / 2, 420, 1100, 60, 3, .02, fill=GREY) + (circ(W * .93, 66, 26, SPOT) if big else '')
    out = bg + shape(poly([(x - 26, y), (x + 90, y - 74), (x + w - 90, y - 74), (x + w + 26, y)]), PAPER, 6) + shape(poly([(x - 26, y), (x + 90, y - 74), (x + w - 90, y - 74), (x + w + 26, y)]), 'url(#t2)')
    arts = rooms(p)
    for i, (a, b, cw, ch) in enumerate(frame(x, y, w, h, cols)):
        q, mx, my = t + .3 + i * .22, a + cw / 2, b + ch / 2
        inner = rect(a, b, cw, ch, SPOT if i == 5 else PAPER) + (rect(a, b, cw, ch, 'url(#t1)') if i % 2 == 0 else '')
        if i < 5:
            inner += put(arts[i], mx, my + 15, .98 if big else .96)
        else:
            inner += put(bust(p, 'pm', 'keen', -1), mx + 56, my + 14, .34) + put(rect(-34, -44, 68, 88, PAPER, 4, 3) + ''.join(tick(-18, -26 + k * 17, .7) + rect(-4, -30 + k * 17, 28, 6, INK, r=3) for k in range(5)), mx - 74, my + 18, 1, -5)
        inner += rect(a, b, cw, 33, INK) + text(ROOMS[i], a + cw / 2, b + 26, 26, 'hit', fill=SPOT if i == 5 else PAPER, track=1.2)
        d = poly([(a, b), (a + cw, b), (a + cw, b + ch), (a, b + ch)])
        out += g(g(inner, extra=p.clip(d)) + shape(d, 'none', 6), p.pop(q, (mx, my)))
    out += rect(x, y, w, h, 'none', 9, stroke=INK) + rect(x - 5, y - 5, w + 10, h + 10, 'none', 5, stroke=PAPER)
    lines = 'I DEFINE IT. THE TEAM BUILDS IT. I TEST IT.' if big else 'I DEFINE IT.\nTHE TEAM BUILDS IT. I TEST IT.'
    f = 33 if big else 34
    by = H - 78 if big else H - 104
    band = g(rect(0, by, W, H, SPOT, 5) + text(lines, W / 2, by + 44 if big else by + 38, f, slant=.08), p.slide(t + 2.0, 0, 140))
    name = sfx(p, 'ONE SYSTEM!', W / 2, 104 if big else 116, 72 if big else 88, t + 1.55, SPOT, -3)
    return out, band + name


DESC = ('A manga scene: after the battle, the whole warehouse. Stock sync was only chapter one. Karim draws the plan of a house with six rooms, then one kettlebell goes through all of them, and every station carries his tag: my spec, tested. '
        'Listing: write it once, sell it everywhere. Stock: one leaves the shelf, and five channels know. Orders: five inboxes become one queue. Warehouse: three boxes look the same, but the barcode knows. '
        'Shipping: packed, labelled, gone. Then he tries to break it, one check fails, and he tests again until all five pass. The whole house lights up, one system: I define it, the team builds it, I test it.')


def page(W, H, name, **L):
    L.update(W=W, H=H)
    p = Page(W, H, DESC, T, 1.2)
    pts = [(14, 14), (W - 14, 14), (W - 14, H - 14), (14, H - 14)]
    film = [(t, f(p, L)) for t, f in ((PLAN, plan), (LIST, listing), (STOCK, stock), (ORDERS, orders), (PICK, pick), (SHIP, ship), (TEST, test), (HOUSE, house))]
    p.add(rect(1, 1, W - 2, H - 2, PAPER, 0, 10), p.panel(pts, shots(p, 14, 14, W - 28, H - 28, film)))
    p.save(name)


if __name__ == '__main__':
    page(1000, 520, '../house.svg', big=True, f=27, tag=1.05)
    page(620, 800, '../house-small.svg', big=False, f=35, tag=1.4)
