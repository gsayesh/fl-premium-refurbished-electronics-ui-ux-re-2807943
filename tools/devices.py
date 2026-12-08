"""Buyback Device - vector device library.
Generates every product render used on the site as clean SVG (no photos, no logos).
Run:  python3 build/tools/devices.py   ->  build/site/assets/img/*.svg
"""
import math, os, random

OUT = os.path.join(os.path.dirname(__file__), '..', 'site', 'assets', 'img')
os.makedirs(OUT, exist_ok=True)


# ---------------------------------------------------------------- helpers
def lg(i, stops, x1=0, y1=0, x2=0, y2=1, units=''):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>'
                for o, c, a in [(st + (None,))[:3] if len(st) == 2 else st for st in stops])
    u = f' gradientUnits="{units}"' if units else ''
    return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{s}</linearGradient>'


def rg(i, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None, units=''):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>'
                for o, c, a in [(st + (None,))[:3] if len(st) == 2 else st for st in stops])
    f = (f' fx="{fx}" fy="{fy}"' if fx is not None else '')
    u = f' gradientUnits="{units}"' if units else ''
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{f}{u}>{s}</radialGradient>'


def blur(i, sd):
    return (f'<filter id="{i}" x="-30%" y="-80%" width="160%" height="260%">'
            f'<feGaussianBlur stdDeviation="{sd}"/></filter>')


def svg(w, h, defs, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs>{defs}</defs>{body}</svg>')


def smooth_closed(pts):
    n = len(pts)
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d + 'Z'


def mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(a, b))


def shadow(p, cx, cy, rx, ry=None, k=1.0):
    """two-layer contact + ambient shadow"""
    ry = ry or rx * 0.035
    return (f'<ellipse cx="{cx}" cy="{cy + ry * 1.6}" rx="{rx * 1.04}" ry="{ry * 2.6}" fill="#0b2a20" opacity="{.13 * k}" filter="url(#{p}b2)"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#06120e" opacity="{.42 * k}" filter="url(#{p}b1)"/>')


def shadow_defs(p, s1=6, s2=16):
    return blur(f'{p}b1', s1) + blur(f'{p}b2', s2)


# ---------------------------------------------------------------- wallpapers
WALL = {
    'forest': dict(bg=('#03140f', '#0a3226'), glow='#1ba38c', a=('#0b5a48', '#13866f'), b=('#2bc296', '#0e7c7b'),
                   c=('#052219', '#0c4535'), hi='#a6f2d6'),
    'lagoon': dict(bg=('#041a1f', '#0b3a40'), glow='#2bb7b0', a=('#0c5d63', '#15938f'), b=('#6ad8c2', '#1a8fa0'),
                   c=('#062a2e', '#0d4b4f'), hi='#c4f8ee'),
    'dawn': dict(bg=('#f6fcf9', '#cfeade'), glow='#ffffff', a=('#a3dfcb', '#62c2a8'), b=('#26a586', '#0e7c7b'),
                 c=('#d6f0e5', '#a9dcc8'), hi='#ffffff'),
    'aurora': dict(bg=('#06121f', '#0b2a3a'), glow='#1e9bb8', a=('#0e4d66', '#1786a0'), b=('#43cbcb', '#2176b4'),
                   c=('#07202e', '#0c3348'), hi='#b8f2f7'),
    'dusk': dict(bg=('#0b1022', '#17284a'), glow='#3ba7a0', a=('#22406f', '#1e6b7a'), b=('#73d8bd', '#2f7fb0'),
                 c=('#0b142b', '#14254a'), hi='#d6fff4'),
}


def wall_ribbons(p, kind):
    w = WALL[kind]
    defs = (lg(f'{p}wbg', [(0, w['bg'][0]), (1, w['bg'][1])], 0, 0, .3, 1) +
            rg(f'{p}wgl', [(0, w['glow'], .62), (1, w['glow'], 0)], .74, .24, .62) +
            lg(f'{p}wa', [(0, w['a'][0]), (1, w['a'][1])], 0, 1, 1, 0) +
            lg(f'{p}wb', [(0, w['b'][0]), (.55, mix(w['b'][0], w['b'][1], .5)), (1, w['b'][1])], 0, .5, 1, .3) +
            lg(f'{p}wc', [(0, w['c'][0]), (1, w['c'][1])], 0, 1, 1, 0) +
            blur(f'{p}wbl', 9))
    top = 'M-100 590 C330 380 650 650 1010 470 S1470 140 1700 180'
    body = (f'<rect width="1600" height="1000" fill="url(#{p}wbg)"/>'
            f'<rect width="1600" height="1000" fill="url(#{p}wgl)"/>'
            f'<path d="M-100 420 C260 300 560 470 860 330 S1340 60 1700 40 L1700 96 C1360 130 1120 390 880 430 S300 390 -100 528 Z" fill="{w["hi"]}" opacity=".10"/>'
            f'<path d="M-100 700 C300 520 620 780 980 600 S1480 280 1700 330 L1700 1100 L-100 1100 Z" fill="url(#{p}wa)"/>'
            f'<path d="{top} L1700 300 C1450 250 1250 560 980 620 S300 620 -100 790 Z" fill="url(#{p}wb)" opacity=".96"/>'
            f'<path d="{top}" fill="none" stroke="{w["hi"]}" stroke-width="12" opacity=".22" filter="url(#{p}wbl)"/>'
            f'<path d="{top}" fill="none" stroke="{w["hi"]}" stroke-width="2.5" opacity=".55"/>'
            f'<path d="M-100 960 C340 780 760 960 1140 800 S1580 690 1700 700 L1700 1100 L-100 1100 Z" fill="url(#{p}wc)"/>')
    return defs, body


def ring_paths(cx, cy, n, r0, dr, seed=3, ar=1.0, col_in='#9bf0d2', col_out='#0e7c7b', w0=2.4, w1=1.2, op0=.95, op1=.22):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(4)]
    out = ''
    for i in range(n):
        r = r0 + i * dr
        amp = 0.010 + i * 0.0022
        pts = []
        for k in range(72):
            t = k / 72 * math.tau
            m = 1 + amp * (math.sin(3 * t + ph[0] + i * .05) + .6 * math.sin(5 * t + ph[1]) + .5 * math.sin(2 * t + ph[2] - i * .04))
            pts.append((cx + r * m * math.cos(t), cy + r * m * math.sin(t) * ar))
        f = i / max(1, n - 1)
        out += (f'<path d="{smooth_closed(pts)}" fill="none" stroke="{mix(col_in, col_out, f)}" '
                f'stroke-width="{w0 + (w1 - w0) * f:.2f}" opacity="{op0 + (op1 - op0) * f:.2f}"/>')
    return out


def wall_rings(p, w, h, cx, cy, dark=True):
    if dark:
        defs = (lg(f'{p}rbg', [(0, '#0a3127'), (1, '#03120d')], 0, 0, .2, 1) +
                rg(f'{p}rgl', [(0, '#1ba38c', .55), (1, '#1ba38c', 0)], cx / w, cy / h, .7))
        rings = ring_paths(cx, cy, 17, min(w, h) * .06, min(w, h) * .062, seed=7)
        body = (f'<rect width="{w}" height="{h}" fill="url(#{p}rbg)"/><rect width="{w}" height="{h}" fill="url(#{p}rgl)"/>'
                + rings + f'<circle cx="{cx}" cy="{cy}" r="{min(w, h) * .025}" fill="#9bf0d2" opacity=".9"/>')
    else:
        defs = (lg(f'{p}rbg', [(0, '#f4fbf7'), (1, '#d5eee3')], 0, 0, .2, 1))
        rings = ring_paths(cx, cy, 15, min(w, h) * .06, min(w, h) * .066, seed=7, col_in='#0e7c7b', col_out='#7fcfb6',
                           op0=.75, op1=.25)
        body = f'<rect width="{w}" height="{h}" fill="url(#{p}rbg)"/>' + rings
    return defs, body


def wallpaper(p, kind, x, y, w, h, rx=0):
    """nested svg wallpaper clipped to the screen rect"""
    if kind.startswith('rings'):
        dark = kind != 'rings-light'
        if w >= h:
            vw, vh = 1600, 1000
            d, b = wall_rings(p, vw, vh, 1040, 640, dark)
        else:
            vw, vh = 1000, 2000
            d, b = wall_rings(p, vw, vh, 560, 1240, dark)
    else:
        if w >= h:
            vw, vh = 1600, 1000
            d, b = wall_ribbons(p, kind)
        else:  # portrait: rotate the landscape art
            vw, vh = 1000, 1600
            d, b0 = wall_ribbons(p, kind)
            b = f'<g transform="translate(1000 0) rotate(90)">{b0}</g>'
    clip = f'<clipPath id="{p}scr"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>'
    return d + clip, (f'<g clip-path="url(#{p}scr)"><svg x="{x}" y="{y}" width="{w}" height="{h}" '
                      f'viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid slice">{b}</svg></g>')


# ---------------------------------------------------------------- laptop (front, open)
def laptop(p, rim, base, wall='forest', bezel='#0a0b0c', notch=True, thin=True, shadowk=1.0):
    X, Y, W, H = 130, 24, 940, 600
    cx = 600
    if thin:
        sx, sy, sw, sh = 150, 44, 900, 562
    else:
        sx, sy, sw, sh = 162, 58, 876, 520
    wd, wb = wallpaper(p, wall, sx, sy, sw, sh, 8)
    defs = (lg(f'{p}rim', [(0, rim[0]), (.5, rim[1]), (1, rim[0])], 0, 0, 1, 0) +
            lg(f'{p}bz', [(0, '#ffffff', .09), (.4, '#ffffff', 0)], 0, 0, 1, 1) +
            lg(f'{p}gl', [(0, '#ffffff', .16), (1, '#ffffff', 0)], 0, 0, 1, .55) +
            lg(f'{p}hg', [(0, '#33373b'), (1, '#0c0d0e')]) +
            lg(f'{p}base', [(0, base[0]), (.5, base[1]), (1, base[2])]) +
            lg(f'{p}nt', [(0, base[2]), (1, base[1])]) + wd + shadow_defs(p))
    body = shadow(p, 600, 668, 575, 9, shadowk)
    body += f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="30" fill="url(#{p}rim)"/>'
    body += f'<rect x="{X + 4}" y="{Y + 4}" width="{W - 8}" height="{H - 4}" rx="27" fill="{bezel}"/>'
    body += f'<rect x="{X + 4}" y="{Y + 4}" width="{W - 8}" height="{H - 4}" rx="27" fill="url(#{p}bz)"/>'
    body += wb
    if notch:
        body += (f'<path d="M{cx - 38} {sy} H{cx + 38} V{sy + 12} Q{cx + 38} {sy + 20} {cx + 30} {sy + 20} H{cx - 30} '
                 f'Q{cx - 38} {sy + 20} {cx - 38} {sy + 12} Z" fill="{bezel}"/>'
                 f'<circle cx="{cx}" cy="{sy + 9}" r="3.6" fill="#17262e"/><circle cx="{cx - 1}" cy="{sy + 8}" r="1.1" fill="#5d7f90"/>')
    else:
        cy = (Y + sy) / 2 + 2
        body += f'<circle cx="{cx}" cy="{cy}" r="3.8" fill="#17262e"/><circle cx="{cx - 1}" cy="{cy - 1}" r="1.2" fill="#5d7f90"/>'
    body += f'<path d="M{sx} {sy} H{sx + sw * .5} L{sx + sw * .3} {sy + sh} H{sx} Z" fill="url(#{p}gl)" clip-path="url(#{p}scr)"/>'
    body += f'<rect x="150" y="618" width="900" height="9" fill="url(#{p}hg)"/>'
    body += (f'<path d="M40 624 H1160 V640 C1160 657 1146 667 1124 667 H76 C54 667 40 657 40 640 Z" fill="url(#{p}base)"/>'
             f'<path d="M41 624.9 H1159" stroke="#fff" stroke-width="1.6" opacity=".85"/>'
             f'<path d="M530 624 H670 C666 634 658 638 646 638 H554 C542 638 534 634 530 624 Z" fill="url(#{p}nt)" opacity=".85"/>')
    return svg(1200, 720, defs, body)


# ---------------------------------------------------------------- laptop top-down views (PDP gallery)
def keyboard_view(p, deck=('#c9cdd1', '#aeb3b8'), well='#121315', key='#0c0d0e'):
    defs = (lg(f'{p}dk', [(0, deck[0]), (1, deck[1])], 0, 0, .25, 1) +
            lg(f'{p}tp', [(0, mix(deck[0], '#ffffff', .25)), (1, deck[0])], 0, 0, 0, 1) +
            lg(f'{p}ks', [(0, '#ffffff', .07), (1, '#ffffff', 0)]) +
            f'<pattern id="{p}gr" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="1.7" fill="#6d7378"/></pattern>'
            + shadow_defs(p, 8, 20))
    body = shadow(p, 600, 772, 540, 12)
    body += f'<rect x="70" y="40" width="1060" height="726" rx="44" fill="url(#{p}dk)"/>'
    body += f'<rect x="71" y="41" width="1058" height="724" rx="43" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>'
    body += f'<rect x="162" y="92" width="876" height="384" rx="14" fill="{well}"/>'
    keys = ''
    x0, wtot, gap = 174, 852, 8
    # function row
    n = 14
    kw = (wtot - gap * (n - 1)) / n
    for i in range(n):
        x = x0 + i * (kw + gap)
        keys += f'<rect x="{x:.1f}" y="102" width="{kw:.1f}" height="34" rx="6" fill="{key}"/>'
        if i == n - 1:
            keys += f'<circle cx="{x + kw / 2:.1f}" cy="119" r="10" fill="none" stroke="#3a3f44" stroke-width="2"/>'
    rows = [[1] * 13 + [1.6], [1.6] + [1] * 13, [1.9] + [1] * 11 + [1.9], [2.45] + [1] * 10 + [2.45]]
    y = 146
    for row in rows:
        u = sum(row)
        unit = (wtot - gap * (len(row) - 1)) / u
        x = x0
        for k in row:
            kw = unit * k
            keys += f'<rect x="{x:.1f}" y="{y}" width="{kw:.1f}" height="58" rx="7" fill="{key}"/>'
            keys += f'<rect x="{x + 2:.1f}" y="{y + 2}" width="{kw - 4:.1f}" height="20" rx="5" fill="url(#{p}ks)"/>'
            x += kw + gap
        y += 66
    # bottom row with inverted-T arrows
    row = [1, 1, 1, 1.25, 5.3, 1.25, 1]
    arrows_w = 3 * 52 + 2 * gap
    unit = (wtot - arrows_w - gap * len(row)) / sum(row)
    x = x0
    for k in row:
        kw = unit * k
        keys += f'<rect x="{x:.1f}" y="{y}" width="{kw:.1f}" height="58" rx="7" fill="{key}"/>'
        x += kw + gap
    for j in range(3):
        ax = x + j * (52 + gap)
        keys += f'<rect x="{ax:.1f}" y="{y + 31}" width="52" height="27" rx="5" fill="{key}"/>'
        if j == 1:
            keys += f'<rect x="{ax:.1f}" y="{y}" width="52" height="27" rx="5" fill="{key}"/>'
    body += keys
    body += f'<rect x="94" y="96" width="50" height="376" rx="8" fill="url(#{p}gr)" opacity=".85"/>'
    body += f'<rect x="1056" y="96" width="50" height="376" rx="8" fill="url(#{p}gr)" opacity=".85"/>'
    body += f'<rect x="398" y="508" width="404" height="236" rx="20" fill="url(#{p}tp)" stroke="#000" stroke-opacity=".10"/>'
    body += f'<path d="M520 766 H680 C676 756 668 752 656 752 H544 C532 752 524 756 520 766 Z" fill="#9aa0a5"/>'
    return svg(1200, 820, defs, body)


def lid_view(p, c=('#c3c7cb', '#9ca1a6')):
    defs = (lg(f'{p}ld', [(0, c[0]), (1, c[1])], 0, 0, 1, 1) +
            lg(f'{p}lh', [(0, '#ffffff', 0), (.45, '#ffffff', .32), (.55, '#ffffff', .05), (1, '#ffffff', 0)], 0, 0, 1, 1) +
            shadow_defs(p, 8, 22))
    body = shadow(p, 600, 760, 520, 14)
    body += f'<rect x="110" y="50" width="980" height="700" rx="40" fill="url(#{p}ld)"/>'
    body += f'<rect x="110" y="50" width="980" height="700" rx="40" fill="url(#{p}lh)"/>'
    body += f'<rect x="112" y="52" width="976" height="696" rx="38" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>'
    body += f'<rect x="250" y="742" width="700" height="8" rx="4" fill="#000" opacity=".12"/>'
    return svg(1200, 820, defs, body)


def ports_view(p, c=('#c9cdd1', '#a3a8ad')):
    defs = (lg(f'{p}sd', [(0, c[0]), (1, c[1])]) + lg(f'{p}sl', [(0, mix(c[0], '#ffffff', .3)), (1, c[0])]) +
            shadow_defs(p, 5, 12))
    body = ''

    def side(cy, ports, label):
        s = shadow(p, 600, cy + 30, 540, 6, .8)
        s += f'<rect x="70" y="{cy - 24}" width="1060" height="20" rx="9" fill="url(#{p}sl)"/>'
        s += f'<rect x="64" y="{cy - 6}" width="1072" height="30" rx="12" fill="url(#{p}sd)"/>'
        s += f'<path d="M70 {cy - 5} H1130" stroke="#000" stroke-opacity=".18" stroke-width="2"/>'
        for (px, kind, name) in ports:
            if kind == 'tb':
                s += f'<rect x="{px - 17}" y="{cy + 3}" width="34" height="12" rx="6" fill="#1b1d20"/>'
            elif kind == 'mag':
                s += f'<rect x="{px - 26}" y="{cy + 4}" width="52" height="10" rx="5" fill="#1b1d20"/>'
            elif kind == 'jack':
                s += f'<circle cx="{px}" cy="{cy + 9}" r="7" fill="#1b1d20"/>'
            elif kind == 'hdmi':
                s += f'<path d="M{px - 24} {cy + 3} H{px + 24} V{cy + 11} L{px + 19} {cy + 16} H{px - 19} L{px - 24} {cy + 11} Z" fill="#1b1d20"/>'
            elif kind == 'sd':
                s += f'<rect x="{px - 34}" y="{cy + 6}" width="68" height="6" rx="3" fill="#1b1d20"/>'
            s += (f'<text x="{px}" y="{cy + 74}" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" '
                  f'font-size="21" font-weight="500" fill="#53605a">{name}</text>')
        s += (f'<text x="70" y="{cy - 50}" font-family="Inter, DejaVu Sans, sans-serif" font-size="22" font-weight="600" '
              f'letter-spacing="2" fill="#0e7c7b">{label}</text>')
        return s

    body += side(190, [(230, 'mag', 'MagSafe 3'), (360, 'tb', 'Thunderbolt 4'), (470, 'tb', 'Thunderbolt 4'),
                       (980, 'jack', '3.5 mm')], 'LEFT SIDE')
    body += side(440, [(250, 'sd', 'SDXC'), (820, 'hdmi', 'HDMI'), (960, 'tb', 'Thunderbolt 4')], 'RIGHT SIDE')
    return svg(1200, 560, defs, body)


# ---------------------------------------------------------------- phones
def phone_back(p, frame, back, kind='pro', lens_ring='#9a958f'):
    """local box 360x720"""
    defs = (lg(f'{p}fr', [(0, frame[0]), (.5, frame[1]), (1, frame[0])], 0, 0, 1, 0) +
            lg(f'{p}bk', [(0, back[0]), (1, back[1])], 0, 0, 1, 1) +
            lg(f'{p}gs', [(0, '#ffffff', .30), (.35, '#ffffff', .06), (.36, '#ffffff', 0)], 0, 0, 1, 1) +
            lg(f'{p}pl', [(0, mix(back[0], '#ffffff', .25)), (1, back[1])], 0, 0, 1, 1) +
            rg(f'{p}ln', [(0, '#2c4a63'), (.45, '#0d1820'), (1, '#030506')], .38, .36, .7) +
            lg(f'{p}lr', [(0, '#4a4c50'), (1, '#121315')], 0, 0, 1, 1))

    def lens(x, y, r=30):
        return (f'<circle cx="{x}" cy="{y + 2}" r="{r + 1}" fill="#000" opacity=".25"/>'
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}lr)" stroke="{lens_ring}" stroke-width="2.6"/>'
                f'<circle cx="{x}" cy="{y}" r="{r * .7:.1f}" fill="#06080a"/>'
                f'<circle cx="{x}" cy="{y}" r="{r * .5:.1f}" fill="url(#{p}ln)"/>'
                f'<ellipse cx="{x - r * .18:.1f}" cy="{y - r * .2:.1f}" rx="{r * .13:.1f}" ry="{r * .09:.1f}" fill="#fff" opacity=".7"/>'
                f'<circle cx="{x + r * .16:.1f}" cy="{y + r * .18:.1f}" r="{r * .05:.1f}" fill="#7fe0c4" opacity=".7"/>')

    b = f'<rect x="20" y="20" width="320" height="680" rx="58" fill="url(#{p}fr)"/>'
    b += f'<rect x="26" y="26" width="308" height="668" rx="53" fill="url(#{p}bk)"/>'
    if kind == 'pro':
        b += f'<rect x="42" y="42" width="156" height="156" rx="40" fill="url(#{p}pl)" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>'
        b += lens(86, 86) + lens(86, 154) + lens(154, 120)
        b += f'<circle cx="154" cy="70" r="9" fill="#f3eee3" stroke="#c9c1b2" stroke-width="1.5"/>'
        b += f'<circle cx="154" cy="170" r="9" fill="#1b1c1e"/><circle cx="121" cy="120" r="3" fill="#5c5852"/>'
    elif kind == 'duo':
        b += f'<rect x="42" y="42" width="140" height="140" rx="36" fill="url(#{p}pl)" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>'
        b += lens(84, 84, 27) + lens(140, 140, 27)
        b += f'<circle cx="142" cy="80" r="8" fill="#f3eee3"/><circle cx="104" cy="114" r="3" fill="#5c5852"/>'
    elif kind == 'galaxy':
        b = f'<rect x="20" y="20" width="320" height="680" rx="40" fill="url(#{p}fr)"/>'
        b += f'<rect x="25" y="25" width="310" height="670" rx="36" fill="url(#{p}bk)"/>'
        for i, yy in enumerate((92, 160, 228)):
            b += lens(86, yy, 27)
        b += f'<circle cx="148" cy="90" r="7" fill="#f3eee3" stroke="#cfc6b6"/>'
    if kind == 'galaxy':
        b += f'<rect x="25" y="25" width="310" height="670" rx="36" fill="url(#{p}gs)"/>'
        b += f'<rect x="339" y="210" width="5" height="96" rx="2" fill="{frame[1]}"/><rect x="339" y="330" width="5" height="56" rx="2" fill="{frame[1]}"/>'
    else:
        b += f'<rect x="26" y="26" width="308" height="668" rx="53" fill="url(#{p}gs)"/>'
        b += (f'<rect x="15" y="150" width="6" height="36" rx="2" fill="{frame[1]}"/>'
              f'<rect x="15" y="212" width="6" height="62" rx="2" fill="{frame[1]}"/>'
              f'<rect x="15" y="288" width="6" height="62" rx="2" fill="{frame[1]}"/>'
              f'<rect x="339" y="230" width="6" height="96" rx="2" fill="{frame[1]}"/>')
    return defs, b


def phone_front(p, frame, wall='rings', island=True, radius=58):
    defs = lg(f'{p}ff', [(0, frame[0]), (.5, frame[1]), (1, frame[0])], 0, 0, 1, 0)
    wd, wb = wallpaper(p, wall, 36, 36, 288, 648, radius - 14)
    defs += wd + lg(f'{p}fg', [(0, '#ffffff', .18), (1, '#ffffff', 0)], 0, 0, 1, .6)
    b = f'<rect x="20" y="20" width="320" height="680" rx="{radius}" fill="url(#{p}ff)"/>'
    b += f'<rect x="25" y="25" width="310" height="670" rx="{radius - 5}" fill="#050606"/>'
    b += wb
    if island:
        b += f'<rect x="134" y="50" width="92" height="30" rx="15" fill="#000"/>'
        b += f'<circle cx="208" cy="65" r="5" fill="#0d1a22"/>'
    else:
        b += f'<circle cx="180" cy="60" r="9" fill="#000"/>'
    # status + lock clock (Inter is a system font, available to <img> SVGs)
    b += (f'<text x="74" y="72" font-family="Inter, sans-serif" font-size="17" font-weight="600" fill="#fff">9:41</text>'
          f'<g fill="#fff"><rect x="252" y="62" width="4" height="8" rx="1"/><rect x="258" y="59" width="4" height="11" rx="1"/>'
          f'<rect x="264" y="56" width="4" height="14" rx="1"/><rect x="276" y="58" width="24" height="12" rx="3.5" fill="none" stroke="#fff" stroke-opacity=".7"/>'
          f'<rect x="278" y="60" width="17" height="8" rx="2"/></g>'
          f'<text x="180" y="150" text-anchor="middle" font-family="Inter, sans-serif" font-size="17" font-weight="500" fill="#fff" fill-opacity=".85">Tuesday, 8 December</text>'
          f'<text x="180" y="236" text-anchor="middle" font-family="Inter Display, Inter, sans-serif" font-size="92" font-weight="600" fill="#fff" fill-opacity=".95" letter-spacing="-2">9:41</text>')
    b += f'<rect x="125" y="668" width="110" height="5" rx="2.5" fill="#fff" opacity=".8"/>'
    b += f'<path d="M36 36 H210 L60 684 H36 Z" fill="url(#{p}fg)" opacity=".55" clip-path="url(#{p}scr)"/>'
    return defs, b


def phone_single(p, frame, back, kind='pro', rot=0):
    d, b = phone_back(p, frame, back, kind)
    d += shadow_defs(p, 7, 14)
    body = shadow(p, 180, 712, 150, 8) + f'<g transform="rotate({rot} 180 360)">{b}</g>'
    return svg(360, 740, d, body)


def phone_pair(p, frame, back, kind='pro', wall='rings'):
    d1, b1 = phone_front(p + 'f', frame, wall)
    d2, b2 = phone_back(p + 'k', frame, back, kind)
    d = d1 + d2 + shadow_defs(p, 7, 16)
    body = (shadow(p, 230, 742, 150, 8) + shadow(p, 480, 752, 150, 8) +
            f'<g transform="translate(40 24) rotate(-5 180 360)">{b1}</g>'
            f'<g transform="translate(300 34) rotate(6 180 360)">{b2}</g>')
    return svg(720, 790, d, body)


# ---------------------------------------------------------------- tablet
def tablet(p, rim=('#cfd3d7', '#9fa5ab'), wall='rings-light', pencil=True):
    wd, wb = wallpaper(p, wall, 52, 52, 496, 716, 22)
    defs = (lg(f'{p}rm', [(0, rim[0]), (.5, rim[1]), (1, rim[0])], 0, 0, 1, 0) + wd +
            lg(f'{p}gl', [(0, '#ffffff', .22), (1, '#ffffff', 0)], 0, 0, 1, .6) +
            lg(f'{p}pc', [(0, '#ffffff'), (.6, '#eef0f2'), (1, '#c9cdd1')], 0, 0, 1, 0) + shadow_defs(p, 7, 16))
    b = shadow(p, 300, 832, 260, 9)
    b += f'<rect x="30" y="30" width="540" height="760" rx="46" fill="url(#{p}rm)"/>'
    b += f'<rect x="35" y="35" width="530" height="750" rx="42" fill="#060707"/>'
    b += wb + f'<circle cx="300" cy="43" r="3.5" fill="#17262e"/>'
    b += f'<path d="M52 52 H330 L120 768 H52 Z" fill="url(#{p}gl)" clip-path="url(#{p}scr)"/>'
    if pencil:
        b += shadow(p, 640, 812, 26, 5, .8)
        b += (f'<g transform="rotate(4 640 420)"><rect x="626" y="96" width="26" height="640" rx="9" fill="url(#{p}pc)"/>'
              f'<path d="M626 736 H652 L642 790 Q639 800 636 790 Z" fill="#e9ecee"/>'
              f'<path d="M634 776 L644 776 L640 798 Z" fill="#4b5157"/></g>')
    return svg(720, 860, defs, b)


# ---------------------------------------------------------------- desktop (all-in-one + tower)
def desktop_set(p, chin=('#b9d3c3', '#8fb39d'), wall='forest', with_tower=True):
    wd, wb = wallpaper(p, wall, 74, 54, 732, 412, 4)
    defs = (lg(f'{p}ch', [(0, chin[0]), (1, chin[1])]) + wd +
            lg(f'{p}st', [(0, mix(chin[0], '#ffffff', .2)), (1, chin[1])], 0, 0, 1, 0) +
            lg(f'{p}tw', [(0, '#3a3f45'), (1, '#16191c')], 0, 0, 1, 1) +
            lg(f'{p}gl', [(0, '#ffffff', .15), (1, '#ffffff', 0)], 0, 0, 1, .6) +
            f'<pattern id="{p}mesh" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.2" fill="#0b0c0e"/></pattern>'
            + shadow_defs(p, 7, 18))
    b = shadow(p, 440, 764, 190, 8) + (shadow(p, 1010, 764, 120, 8) if with_tower else '')
    # tower
    tw = ''
    tw += f'<rect x="900" y="196" width="220" height="566" rx="16" fill="url(#{p}tw)"/>'
    tw += f'<rect x="918" y="250" width="184" height="480" rx="10" fill="#24282d"/>'
    tw += f'<rect x="926" y="258" width="168" height="464" rx="7" fill="url(#{p}mesh)"/>'
    tw += f'<rect x="950" y="212" width="120" height="18" rx="9" fill="#0d0f11"/>'
    tw += f'<circle cx="1084" cy="221" r="7" fill="#12161a" stroke="#2fd3a6" stroke-width="2.4"/>'
    tw += f'<path d="M902 200 H1118" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>'
    if with_tower:
        b += tw
    # all-in-one
    b += f'<path d="M378 586 H502 L528 744 H352 Z" fill="url(#{p}st)"/>'
    b += f'<rect x="316" y="740" width="248" height="16" rx="7" fill="url(#{p}st)"/>'
    b += f'<rect x="56" y="36" width="768" height="560" rx="22" fill="url(#{p}ch)"/>'
    b += f'<path d="M78 36 H802 A22 22 0 0 1 824 58 V484 H56 V58 A22 22 0 0 1 78 36 Z" fill="#f4f6f5"/>'
    b += f'<rect x="64" y="44" width="752" height="432" rx="10" fill="#0b0c0d"/>'
    b += wb + f'<path d="M74 54 H430 L260 466 H74 Z" fill="url(#{p}gl)" clip-path="url(#{p}scr)"/>'
    b += f'<path d="M57 484 H823" stroke="#000" stroke-opacity=".06" stroke-width="2"/>'
    return svg(1180 if with_tower else 880, 800, defs, b)


def tower(p):
    defs = (lg(f'{p}tw', [(0, '#3a3f45'), (1, '#16191c')], 0, 0, 1, 1) +
            f'<pattern id="{p}mesh" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.2" fill="#0b0c0e"/></pattern>'
            + shadow_defs(p, 7, 16))
    b = shadow(p, 200, 704, 130, 8)
    b += f'<rect x="80" y="40" width="240" height="664" rx="18" fill="url(#{p}tw)"/>'
    b += f'<rect x="100" y="104" width="200" height="570" rx="10" fill="#24282d"/>'
    b += f'<rect x="108" y="112" width="184" height="554" rx="7" fill="url(#{p}mesh)"/>'
    b += f'<rect x="130" y="58" width="140" height="22" rx="11" fill="#0d0f11"/>'
    b += f'<circle cx="286" cy="69" r="8" fill="#12161a" stroke="#2fd3a6" stroke-width="2.6"/>'
    return svg(400, 740, defs, b)


# ---------------------------------------------------------------- watch
def watch(p, case=('#42485a', '#1f232c'), band=('#a3c2ad', '#7fa58d'), face='#000'):
    defs = (lg(f'{p}cs', [(0, case[0]), (.5, case[1]), (1, case[0])], 0, 0, 1, 0) +
            lg(f'{p}bd', [(0, band[1]), (.5, band[0]), (1, band[1])], 0, 0, 1, 0) +
            lg(f'{p}gl', [(0, '#ffffff', .2), (1, '#ffffff', 0)], 0, 0, 1, .7) +
            lg(f'{p}ar', [(0, '#2fd3a6'), (1, '#9bf0d2')], 0, 0, 1, 1) + shadow_defs(p, 6, 14))
    b = shadow(p, 160, 506, 70, 6)
    b += f'<path d="M98 0 H222 V150 H98 Z" fill="url(#{p}bd)"/><path d="M98 360 H222 V500 Q160 512 98 500 Z" fill="url(#{p}bd)"/>'
    b += f'<path d="M98 30 H222 M98 470 H222" stroke="#000" stroke-opacity=".08" stroke-width="2"/>'
    b += f'<rect x="250" y="168" width="16" height="50" rx="6" fill="url(#{p}cs)"/>'
    for yy in range(174, 214, 6):
        b += f'<path d="M252 {yy} H264" stroke="#000" stroke-opacity=".25"/>'
    b += f'<rect x="252" y="250" width="9" height="56" rx="4" fill="url(#{p}cs)"/>'
    b += f'<rect x="52" y="112" width="206" height="276" rx="62" fill="url(#{p}cs)"/>'
    b += f'<rect x="62" y="122" width="186" height="256" rx="54" fill="{face}"/>'
    # analog face, green accents
    cx, cy = 155, 250
    for k in range(60):
        a = k / 60 * math.tau
        r1, r2, sw, op = (92, 78, 3.4, .95) if k % 5 == 0 else (92, 86, 1.4, .4)
        b += (f'<path d="M{cx + r1 * math.sin(a):.1f} {cy - r1 * math.cos(a):.1f} L{cx + r2 * math.sin(a):.1f} '
              f'{cy - r2 * math.cos(a):.1f}" stroke="#fff" stroke-width="{sw}" stroke-linecap="round" opacity="{op}"/>')
    b += f'<circle cx="{cx}" cy="{cy + 40}" r="20" fill="none" stroke="#1d3a31" stroke-width="5"/>'
    b += f'<path d="M{cx} {cy + 20} A20 20 0 1 1 {cx - 19} {cy + 46}" fill="none" stroke="url(#{p}ar)" stroke-width="5" stroke-linecap="round"/>'
    for ang, ln, w_, col in ((-60, 46, 7, '#ffffff'), (60, 70, 5, '#ffffff'), (200, 80, 2, '#2fd3a6')):
        a = math.radians(ang)
        b += (f'<path d="M{cx} {cy} L{cx + ln * math.sin(a):.1f} {cy - ln * math.cos(a):.1f}" stroke="{col}" '
              f'stroke-width="{w_}" stroke-linecap="round"/>')
    b += f'<circle cx="{cx}" cy="{cy}" r="6" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="2.5" fill="#2fd3a6"/>'
    b += f'<rect x="62" y="122" width="186" height="256" rx="54" fill="url(#{p}gl)"/>'
    return svg(320, 520, defs, b)


# ---------------------------------------------------------------- accessories
def earbuds(p):
    defs = (lg(f'{p}w', [(0, '#ffffff'), (.7, '#eef1f3'), (1, '#d3d8dc')], 0, 0, .3, 1) +
            lg(f'{p}s', [(0, '#ffffff'), (1, '#dfe3e6')], 0, 0, 1, 0) + shadow_defs(p, 7, 16))
    b = shadow(p, 220, 452, 170, 8) + shadow(p, 560, 452, 90, 6)
    b += f'<rect x="50" y="170" width="340" height="280" rx="96" fill="url(#{p}w)" stroke="#cfd5d9" stroke-width="2"/>'
    b += f'<path d="M58 262 H382" stroke="#b9c0c5" stroke-width="2"/>'
    b += f'<rect x="212" y="330" width="16" height="6" rx="3" fill="#2fd3a6"/>'

    def bud(x, y, rot):
        return (f'<g transform="rotate({rot} {x} {y})">'
                f'<rect x="{x - 15}" y="{y + 10}" width="30" height="150" rx="15" fill="url(#{p}s)" stroke="#cfd5d9"/>'
                f'<ellipse cx="{x}" cy="{y}" rx="46" ry="42" fill="url(#{p}w)" stroke="#cfd5d9"/>'
                f'<ellipse cx="{x - 30}" cy="{y - 6}" rx="20" ry="26" fill="#e3e7ea" stroke="#cfd5d9"/>'
                f'<ellipse cx="{x + 10}" cy="{y - 14}" rx="10" ry="5" fill="#2b2f33" opacity=".8"/>'
                f'<rect x="{x - 6}" y="{y + 130}" width="12" height="20" rx="5" fill="#9aa1a7"/></g>')
    b += bud(520, 230, -18) + bud(640, 250, 14)
    return svg(760, 520, defs, b)


def charger(p):
    defs = (lg(f'{p}w', [(0, '#ffffff'), (1, '#dde2e5')], 0, 0, .4, 1) + shadow_defs(p, 7, 16))
    b = shadow(p, 200, 452, 130, 7)
    b += f'<rect x="80" y="140" width="240" height="300" rx="40" fill="url(#{p}w)" stroke="#cfd5d9" stroke-width="2"/>'
    b += f'<rect x="168" y="270" width="64" height="22" rx="11" fill="#2b2f33"/><rect x="180" y="278" width="40" height="6" rx="3" fill="#6d747a"/>'
    b += (f'<path d="M200 292 C200 380 360 330 420 400 S520 470 600 420" fill="none" stroke="#cfd5d9" stroke-width="18" stroke-linecap="round"/>'
          f'<path d="M200 292 C200 380 360 330 420 400 S520 470 600 420" fill="none" stroke="#fbfcfc" stroke-width="13" stroke-linecap="round"/>'
          f'<rect x="590" y="398" width="70" height="36" rx="12" transform="rotate(-30 625 416)" fill="#f1f3f4" stroke="#cfd5d9" stroke-width="2"/>')
    return svg(720, 520, defs, b)


def hub(p):
    defs = lg(f'{p}a', [(0, '#c9cdd1'), (1, '#8f959a')]) + shadow_defs(p, 6, 14)
    b = shadow(p, 360, 330, 260, 7)
    b += f'<rect x="90" y="190" width="540" height="130" rx="34" fill="url(#{p}a)"/>'
    b += f'<rect x="92" y="192" width="536" height="40" rx="20" fill="#fff" opacity=".35"/>'
    for i, (w_, h_) in enumerate(((60, 22), (60, 22), (44, 16), (34, 12), (34, 12))):
        x = 150 + i * 92
        b += f'<rect x="{x}" y="{255 - h_ / 2}" width="{w_}" height="{h_}" rx="{min(6, h_ / 2)}" fill="#1b1d20"/>'
    b += f'<path d="M630 255 C700 255 690 360 610 380" fill="none" stroke="#2b2f33" stroke-width="12" stroke-linecap="round"/>'
    return svg(720, 420, defs, b)


def sleeve(p):
    defs = (lg(f'{p}f', [(0, '#7fa58d'), (1, '#4f7a62')], 0, 0, 1, 1) +
            f'<pattern id="{p}t" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6 L6 0" stroke="#fff" stroke-opacity=".07"/></pattern>'
            + shadow_defs(p, 7, 16))
    b = shadow(p, 360, 470, 280, 8)
    b += f'<rect x="70" y="80" width="580" height="390" rx="36" fill="url(#{p}f)"/>'
    b += f'<rect x="70" y="80" width="580" height="390" rx="36" fill="url(#{p}t)"/>'
    b += f'<path d="M110 120 H610" stroke="#24453a" stroke-width="7" stroke-linecap="round"/>'
    b += f'<path d="M110 120 H610" stroke="#c7d9cc" stroke-width="2" stroke-dasharray="4 5"/>'
    b += f'<rect x="590" y="108" width="34" height="24" rx="6" fill="#d9dee2"/>'
    b += f'<rect x="250" y="300" width="220" height="60" rx="14" fill="#fff" opacity=".12"/>'
    return svg(720, 520, defs, b)


def mouse(p):
    defs = lg(f'{p}w', [(0, '#ffffff'), (1, '#d9dee2')], 0, 0, 1, 1) + shadow_defs(p, 6, 14)
    b = shadow(p, 360, 460, 120, 8)
    b += f'<rect x="250" y="70" width="220" height="390" rx="110" fill="url(#{p}w)" stroke="#cfd5d9" stroke-width="2"/>'
    b += f'<path d="M360 80 V200" stroke="#cfd5d9" stroke-width="2"/>'
    b += f'<ellipse cx="330" cy="150" rx="40" ry="70" fill="#fff" opacity=".6"/>'
    return svg(720, 520, defs, b)


def ssd(p):
    defs = (lg(f'{p}pcb', [(0, '#16352b'), (1, '#0b1f19')]) + lg(f'{p}lb', [(0, '#24292d'), (1, '#15181b')]) +
            lg(f'{p}au', [(0, '#f2d27d'), (1, '#b98f34')]) + shadow_defs(p, 6, 14))
    b = shadow(p, 330, 172, 290, 5)
    b += f'<path d="M30 60 H600 A10 10 0 0 1 610 70 V88 A12 12 0 0 0 610 112 V130 A10 10 0 0 1 600 140 H30 Z" fill="url(#{p}pcb)"/>'
    for i in range(16):
        if i == 5:
            continue
        b += f'<rect x="32" y="{66 + i * 4.6:.1f}" width="26" height="3" rx="1" fill="url(#{p}au)"/>'
    b += f'<rect x="78" y="76" width="56" height="48" rx="4" fill="#0d0e10"/><rect x="82" y="80" width="48" height="10" rx="2" fill="#fff" opacity=".06"/>'
    b += f'<rect x="150" y="68" width="420" height="64" rx="6" fill="url(#{p}lb)"/>'
    b += f'<rect x="150" y="68" width="10" height="64" rx="3" fill="#2fd3a6"/>'
    b += (f'<text x="178" y="98" font-family="Inter, sans-serif" font-size="20" font-weight="700" fill="#e9f5f0">NVMe M.2 SSD</text>'
          f'<text x="178" y="121" font-family="Inter, sans-serif" font-size="15" font-weight="500" fill="#8fb7a8">1 TB · PCIe 4.0 · Certified</text>')
    return svg(660, 200, defs, b)


def ram(p):
    defs = (lg(f'{p}pcb', [(0, '#1d6a4c'), (1, '#0f4632')]) + lg(f'{p}au', [(0, '#f2d27d'), (1, '#b98f34')]) +
            shadow_defs(p, 6, 14))
    b = shadow(p, 330, 236, 290, 5)
    b += f'<path d="M30 40 H630 V210 H360 V198 H344 V210 H30 Z" fill="url(#{p}pcb)"/>'
    for i in range(4):
        b += f'<rect x="{60 + i * 140}" y="70" width="110" height="70" rx="5" fill="#0e0f11"/>'
        b += f'<rect x="{64 + i * 140}" y="74" width="102" height="14" rx="3" fill="#fff" opacity=".06"/>'
    x = 40
    while x < 620:
        if not (330 < x < 368):
            b += f'<rect x="{x}" y="186" width="6" height="22" rx="1.5" fill="url(#{p}au)"/>'
        x += 10
    b += f'<rect x="440" y="150" width="150" height="26" rx="3" fill="#e9efe9"/>'
    b += f'<text x="452" y="168" font-family="Inter, sans-serif" font-size="14" font-weight="700" fill="#0b3b2e">16 GB DDR4</text>'
    return svg(660, 260, defs, b)


def combo(name, parts, w, h):
    """compose several existing svg files into one image using nested <image>-free inline svg"""
    inner = ''
    for fn, x, y, sw in parts:
        src = open(os.path.join(OUT, fn)).read()
        vb = src.split('viewBox="')[1].split('"')[0].split()
        vw, vh = float(vb[2]), float(vb[3])
        sh = sw * vh / vw
        body = src[src.index('>') + 1:src.rindex('</svg>')]
        # re-prefix ids to stay unique
        tag = fn.replace('.svg', '').replace('-', '')
        body = body.replace('id="', f'id="{tag}').replace('url(#', f'url(#{tag}')
        inner += f'<svg x="{x}" y="{y}" width="{sw}" height="{sh:.1f}" viewBox="0 0 {vw} {vh}">{body}</svg>'
    write(name, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{inner}</svg>')


def write(name, s):
    with open(os.path.join(OUT, name), 'w') as f:
        f.write(s)


# ---------------------------------------------------------------- palettes
SPACE = (('#9a9fa4', '#64696e'), ('#b9bdc1', '#8d9297', '#5c6166'))
SILVER = (('#e1e4e7', '#a9aeb3'), ('#eef0f2', '#cdd1d5', '#979da2'))
MIDNIGHT = (('#465063', '#232833'), ('#545e72', '#363d4b', '#1d2129'))
STARLIGHT = (('#efe7da', '#c8bead'), ('#f4eee4', '#dad1c2', '#b0a591'))
GOLD = (('#f0e2d2', '#cbb59c'), ('#f5e9dc', '#dfccb6', '#b49c82'))
BLACK = (('#303135', '#141517'), ('#35363a', '#232427', '#0f1011'))
GRAPHITE = (('#4a4e54', '#26292d'), ('#575b62', '#3a3d42', '#1e2023'))
SLATE = (('#4a586c', '#273140'), ('#56667c', '#3a4758', '#1c2430'))
PLATINUM = (('#e7e7e3', '#b8b9b4'), ('#efefec', '#d3d4d0', '#a0a29d'))

if __name__ == '__main__':
    L = [
        ('mbp14-grey.svg', 'a', SPACE, 'rings', True, True),
        ('mbp14-silver.svg', 'b', SILVER, 'forest', True, True),
        ('mbp16-silver.svg', 'c', SILVER, 'lagoon', True, True),
        ('mba-midnight.svg', 'd', MIDNIGHT, 'dusk', True, True),
        ('mba-starlight.svg', 'e', STARLIGHT, 'dawn', True, True),
        ('mba-m1-gold.svg', 'f', GOLD, 'lagoon', False, False),
        ('thinkpad-black.svg', 'g', BLACK, 'aurora', False, False),
        ('latitude-graphite.svg', 'h', GRAPHITE, 'forest', False, True),
        ('xps-silver.svg', 'i', SILVER, 'aurora', False, True),
        ('elitebook-silver.svg', 'j', SILVER, 'lagoon', False, False),
        ('zenbook-slate.svg', 'k', SLATE, 'dusk', False, True),
        ('surface-platinum.svg', 'l', PLATINUM, 'dawn', False, True),
        ('t14s-black.svg', 'm', BLACK, 'forest', False, False),
    ]
    for fn, p, (rim, base), wall, notch, thin in L:
        write(fn, laptop(p, rim, base, wall, notch=notch, thin=thin))

    write('mbp-keyboard.svg', keyboard_view('k', ('#b4b8bc', '#8f9499')))
    write('mbp-lid.svg', lid_view('l', ('#aeb2b6', '#7f8489')))
    write('mbp-ports.svg', ports_view('p', ('#b4b8bc', '#878c91')))
    write('mbp-keyboard-silver.svg', keyboard_view('k2', ('#dfe2e5', '#bfc3c7')))

    NAT = (('#b8b2a8', '#8a847a'), ('#d6d1c8', '#b9b3a8'))
    BLUE_T = (('#4a5666', '#2c3542'), ('#46525f', '#2b343f'))
    BLACK_T = (('#4a4b4d', '#232426'), ('#3a3b3e', '#1d1e20'))
    write('iphone15pro-natural.svg', phone_pair('n', NAT[0], NAT[1], 'pro', 'rings'))
    write('iphone15pro-blue.svg', phone_single('u', BLUE_T[0], BLUE_T[1], 'pro', 4))
    write('iphone15pro-black.svg', phone_single('bk', BLACK_T[0], BLACK_T[1], 'pro', 4))
    write('iphone14-midnight.svg', phone_pair('m', ('#3c4450', '#1f252d'), ('#2a313b', '#1a1f26'), 'duo', 'dusk'))
    write('iphone14-blue.svg', phone_single('ib', ('#b7c9d9', '#8ea6bb'), ('#b6cde0', '#9db7cd'), 'duo', 4))
    write('iphone13-starlight.svg', phone_single('st', ('#efe9df', '#cbc2b3'), ('#f3eee6', '#ddd5c8'), 'duo', 4))
    write('galaxy-s23-green.svg', phone_pair('g', ('#9fb5a6', '#6f8a78'), ('#b9cdbf', '#97b1a0'), 'galaxy', 'forest'))
    write('galaxy-s23-black.svg', phone_single('gb', ('#3a3c40', '#1a1b1d'), ('#2b2d31', '#18191b'), 'galaxy', 4))
    write('ipad-air-blue.svg', tablet('t', ('#a9bcd0', '#7f95ab'), 'rings-light'))
    write('ipad-silver.svg', tablet('t2', ('#d8dbde', '#a9aeb3'), 'lagoon', pencil=False))
    write('desktop-set.svg', desktop_set('ds'))
    write('imac-green.svg', desktop_set('ds2', with_tower=False))
    write('tower.svg', tower('tw'))
    write('watch-midnight.svg', watch('w', ('#465063', '#20242d'), ('#a6c4b0', '#7fa58d')))
    write('watch-starlight.svg', watch('w2', ('#efe7da', '#c2b8a6'), ('#25443a', '#16302a')))
    write('earbuds.svg', earbuds('e'))
    write('charger.svg', charger('c'))
    write('hub.svg', hub('h'))
    write('sleeve.svg', sleeve('s'))
    write('mouse.svg', mouse('mo'))
    write('ssd.svg', ssd('sd'))
    write('ram.svg', ram('r'))
    # composites
    combo('accessories-set.svg', [('charger.svg', 0, 70, 430), ('earbuds.svg', 300, 120, 520)], 820, 520)
    combo('parts-set.svg', [('ram.svg', 20, 20, 600), ('ssd.svg', 120, 210, 560)], 720, 400)
    combo('mbp-box.svg', [('mbp-lid.svg', 0, 40, 860), ('charger.svg', 690, 300, 470)], 1200, 820)
    print('written', len(os.listdir(OUT)), 'files')


def deco_rings():
    """decorative growth-ring artwork (transparent) for hero / impact backgrounds"""
    write('rings-light.svg', svg(1000, 1000, '', ring_paths(500, 500, 15, 70, 30, seed=11, col_in='#0e7c7b', col_out='#9cc9b6',
                                                          w0=1.6, w1=1.0, op0=.55, op1=.18)))
    write('rings-dark.svg', svg(1000, 1000, '', ring_paths(500, 500, 15, 60, 30, seed=5, col_in='#9bf0d2', col_out='#1b8a63',
                                                         w0=1.6, w1=1.0, op0=.5, op1=.14)))


deco_rings()
