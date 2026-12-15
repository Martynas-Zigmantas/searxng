# Draws client/simple/static/img/whatsnew/christmas.svg (the What's new card for Christmas, Dec 2026):
# a plump, cartoony Santa hat (soft gradients and glossy highlights, no hard outlines) with a fluffy brim and pom-pom,
# a holly sprig, gold sparkles and falling snow over a winter night with snowy hills.
# Re-render: python3 brand/whatsnew/christmas.py  (from the repo root), then npm run build in client/simple.
import math, random
random.seed(25)
W, H = 640, 352
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">',
'''<defs>
<radialGradient id="sky" cx="50%" cy="30%" r="85%"><stop offset="0" stop-color="#2d5e8c"/><stop offset="0.55" stop-color="#173a63"/><stop offset="1" stop-color="#0a1a33"/></radialGradient>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffe9b0" stop-opacity="0.5"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></radialGradient>
<radialGradient id="red" cx="32%" cy="28%" r="80%"><stop offset="0" stop-color="#ff6b6b"/><stop offset="0.45" stop-color="#e02f3c"/><stop offset="1" stop-color="#8e1222"/></radialGradient>
<linearGradient id="fold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a0e1c" stop-opacity="0"/><stop offset="1" stop-color="#6a0a18" stop-opacity="0.45"/></linearGradient>
<radialGradient id="fluff" cx="38%" cy="30%" r="75%"><stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#f1f4fb"/><stop offset="1" stop-color="#c3cde3"/></radialGradient>
<linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef4ff"/><stop offset="1" stop-color="#b9c9e6"/></linearGradient>
<linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4fbf6a"/><stop offset="1" stop-color="#1d7a3d"/></linearGradient>
<radialGradient id="berry" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ff8a8a"/><stop offset="0.5" stop-color="#d81e2e"/><stop offset="1" stop-color="#7d0a16"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff2c2"/><stop offset="1" stop-color="#f2c14e"/></linearGradient>
</defs>''',
f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']

# far snowflakes (small, faint) behind everything
for _ in range(90):
    x, y, r = random.uniform(0, W), random.uniform(0, H), random.uniform(0.6, 1.8)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#ffffff" opacity="{random.uniform(0.25, 0.7):.2f}"/>')
out.append('<circle cx="318" cy="180" r="190" fill="url(#glow)"/>')

# snowy hills
out.append('<path d="M0 300 C90 268 170 286 250 300 C330 314 400 280 480 284 C560 288 610 302 640 296 V352 H0 Z" fill="#a9bddf" opacity="0.6"/>')
out.append('<path d="M0 322 C110 300 200 312 300 318 C410 325 520 300 640 314 V352 H0 Z" fill="url(#hill)"/>')

# soft shadow under the hat
out.append('<ellipse cx="300" cy="306" rx="140" ry="13" fill="#0a1a33" opacity="0.35"/>')

# the hat: a plump cone whose tip flops over to the right
body = ('M196 270 C186 200 220 130 290 100 C348 76 420 88 458 128 C482 153 492 184 486 210 '
        'C474 189 455 170 428 164 C400 159 383 182 389 218 C392 238 399 256 406 270 Z')
out.append(f'<path d="{body}" fill="url(#red)"/>')
# the fold where the tip bends, and a darker inner side of the flop
out.append('<path d="M330 104 C380 112 410 140 424 165 C402 160 386 176 388 204 C370 170 356 136 330 104 Z" fill="url(#fold)"/>')
out.append('<path d="M428 164 C455 170 474 189 486 210 C470 196 452 186 430 182 Z" fill="#7a0e1c" opacity="0.35"/>')
# glossy highlights (the cartoon shine)
out.append('<path d="M222 236 C214 186 238 142 286 118" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity="0.32"/>')
out.append('<path d="M300 106 C326 98 350 97 370 100" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.38"/>')
out.append('<circle cx="240" cy="160" r="5" fill="#ffffff" opacity="0.55"/>')


def fluffy(cx, cy, rx, ry, n, bump, seed):
    """A cloud-like blob: a ring of bumps around an ellipse, filled with the fluff gradient."""
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r1 = 1 + rnd.uniform(-0.04, 0.04)
        x1, y1 = cx + rx * r1 * math.cos(a), cy + ry * r1 * math.sin(a)
        a2 = 2 * math.pi * (i + 0.5) / n
        x2 = cx + (rx + bump) * math.cos(a2)
        y2 = cy + (ry + bump) * math.sin(a2)
        pts.append((x1, y1, x2, y2))
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f} '
    for i in range(n):
        nx, ny = pts[(i + 1) % n][0], pts[(i + 1) % n][1]
        d += f'Q{pts[i][2]:.1f} {pts[i][3]:.1f} {nx:.1f} {ny:.1f} '
    return d + 'Z'


# the brim: a fat fluffy roll
out.append(f'<path d="{fluffy(301, 278, 128, 26, 22, 9, 3)}" fill="url(#fluff)"/>')
out.append('<path d="M190 284 C240 300 360 302 412 286" fill="none" stroke="#a9b6d3" stroke-width="5" stroke-linecap="round" opacity="0.5"/>')
out.append('<path d="M200 268 C250 258 330 256 380 262" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.9"/>')

# holly sprig on the brim, left of centre
def leaf(x, y, ang, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({ang}) scale({s})">'
            '<path d="M0 0 C6 -10 14 -12 22 -9 C24 -14 30 -15 34 -12 C34 -6 38 -2 44 0 C38 2 34 6 34 12 '
            'C30 15 24 14 22 9 C14 12 6 10 0 0 Z" fill="url(#leaf)"/>'
            '<path d="M2 0 H40" stroke="#16602f" stroke-width="1.6" stroke-linecap="round" opacity="0.8"/></g>')
out.append(leaf(232, 268, -160, 1.05))
out.append(leaf(240, 270, -28, 1.0))
for bx, by, r in [(236, 262, 7.5), (226, 270, 6.8), (245, 271, 6.5)]:
    out.append(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="url(#berry)"/>')
    out.append(f'<circle cx="{bx - r * 0.35:.1f}" cy="{by - r * 0.4:.1f}" r="{r * 0.28:.1f}" fill="#ffffff" opacity="0.85"/>')

# the pom-pom at the tip
out.append(f'<path d="{fluffy(489, 224, 25, 24, 14, 7, 9)}" fill="url(#fluff)"/>')
out.append('<circle cx="481" cy="214" r="7" fill="#ffffff" opacity="0.9"/>')

# gold sparkles
def sparkle(x, y, s, o=1.0):
    return (f'<path transform="translate({x},{y}) scale({s})" d="M0 -12 C1.5 -3 3 -1.5 12 0 C3 1.5 1.5 3 0 12 '
            f'C-1.5 3 -3 1.5 -12 0 C-3 -1.5 -1.5 -3 0 -12 Z" fill="url(#gold)" opacity="{o}"/>')
for x, y, s in [(168, 120, 1.25), (528, 120, 1.0), (432, 62, 0.75), (150, 228, 0.7), (560, 236, 0.85),
                (236, 74, 0.6), (380, 240, 0.55)]:
    out.append(sparkle(x, y, s))

# near snowflakes (bigger, a few over the hat)
for _ in range(26):
    x, y, r = random.uniform(0, W), random.uniform(0, 300), random.uniform(1.8, 3.4)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#ffffff" opacity="{random.uniform(0.6, 0.95):.2f}"/>')
out.append('</svg>')
open('client/simple/static/img/whatsnew/christmas.svg', 'w').write('\n'.join(out))
print('wrote client/simple/static/img/whatsnew/christmas.svg')
