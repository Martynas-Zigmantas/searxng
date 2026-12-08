# Draws client/simple/static/img/whatsnew/shared-keys.svg (the What's new card for shared mailboxes' keys, Dec 2026):
# a sealed letter in the middle (gold wax seal with a cross), golden threads out to three people, a key travelling on
# each thread: everyone who uses a shared mailbox can open its letters.
# Re-render: python3 brand/whatsnew/shared-keys.py  (from the repo root), then npm run build in client/simple.
import math, random
random.seed(12)
W, H = 640, 352
cx, cy = 320, 212
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">',
'''<defs>
<radialGradient id="bg" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="#7a2a5c"/><stop offset="0.5" stop-color="#4a1238"/><stop offset="1" stop-color="#1e0616"/></radialGradient>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f3d38c" stop-opacity="0.45"/><stop offset="1" stop-color="#f3d38c" stop-opacity="0"/></radialGradient>
<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf3e2"/><stop offset="1" stop-color="#e9dcc0"/></linearGradient>
<radialGradient id="wax" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#d8484f"/><stop offset="0.6" stop-color="#a3242b"/><stop offset="1" stop-color="#6e1218"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6dc95"/><stop offset="1" stop-color="#c9a24a"/></linearGradient>
</defs>''',
f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
# faint stars / dust
for _ in range(70):
    x, y, r = random.uniform(0, W), random.uniform(0, H), random.uniform(0.4, 1.4)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#f4ebd6" opacity="{random.uniform(0.15, 0.6):.2f}"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="150" fill="url(#glow)"/>')

people = [(118, 268, "#2f8f83"), (320, 104, "#c9a24a"), (522, 268, "#c4566a")]
def key(x, y, ang):
    # a small gold key, bow + shaft + two teeth, rotated along the thread
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">'
            f'<circle cx="-9" cy="0" r="6.5" fill="none" stroke="url(#gold)" stroke-width="3.2"/>'
            f'<path d="M-2.5 0 H13 M8 0 V5 M12 0 V4" stroke="url(#gold)" stroke-width="3.2" stroke-linecap="round" fill="none"/></g>')
for px, py, col in people:
    # thread from the letter to the person, a gentle curve
    mx, my = (cx + px) / 2, (cy + py) / 2 - 18
    out.append(f'<path d="M{cx},{cy} Q{mx:.1f},{my:.1f} {px},{py}" fill="none" stroke="#f3d38c" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round" opacity="0.85"/>')
    # the key, 55 % of the way along the curve, turned along it
    t = 0.55
    bx = (1 - t) ** 2 * cx + 2 * (1 - t) * t * mx + t ** 2 * px
    by = (1 - t) ** 2 * cy + 2 * (1 - t) * t * my + t ** 2 * py
    dx = 2 * (1 - t) * (mx - cx) + 2 * t * (px - mx)
    dy = 2 * (1 - t) * (my - cy) + 2 * t * (py - my)
    out.append(key(bx, by, math.degrees(math.atan2(dy, dx))))
for px, py, col in people:
    # a person: round badge with head + shoulders
    out.append(f'<circle cx="{px}" cy="{py}" r="31" fill="#1e0616" opacity="0.55"/>')
    out.append(f'<circle cx="{px}" cy="{py}" r="27" fill="{col}" stroke="#f4ebd6" stroke-opacity="0.8" stroke-width="2.5"/>')
    out.append(f'<circle cx="{px}" cy="{py - 7}" r="8.5" fill="#f4ebd6"/>')
    out.append(f'<path d="M{px - 15},{py + 17} Q{px - 14},{py + 3} {px},{py + 3} Q{px + 14},{py + 3} {px + 15},{py + 17} Z" fill="#f4ebd6"/>')

# the letter: an envelope seen from the front, flap closed with the wax seal
ew, eh = 150, 98
ex, ey = cx - ew / 2, cy - eh / 2
out.append(f'<rect x="{ex + 4}" y="{ey + 8}" width="{ew}" height="{eh}" rx="7" fill="#12040e" opacity="0.45"/>')
out.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="{eh}" rx="7" fill="url(#paper)"/>')
out.append(f'<path d="M{ex + 3},{ey + 3} L{cx},{ey + eh * 0.58} L{ex + ew - 3},{ey + 3}" fill="#efe2c6" stroke="#cdb98f" stroke-width="1.6" stroke-linejoin="round"/>')
out.append(f'<path d="M{ex + 3},{ey + eh - 3} L{cx - 22},{ey + eh * 0.55} M{ex + ew - 3},{ey + eh - 3} L{cx + 22},{ey + eh * 0.55}" stroke="#d6c39b" stroke-width="1.4"/>')
sx, sy = cx, ey + eh * 0.58
# wax seal: a wobbly round blob, then a ring and a cross pressed into it
pts = []
for i in range(28):
    a = 2 * math.pi * i / 28
    r = 21 + random.uniform(-1.6, 1.6)
    pts.append(f'{sx + r * math.cos(a):.1f},{sy + r * math.sin(a):.1f}')
out.append(f'<polygon points="{" ".join(pts)}" fill="url(#wax)"/>')
out.append(f'<circle cx="{sx}" cy="{sy}" r="14.5" fill="none" stroke="#6e1218" stroke-width="1.6" opacity="0.8"/>')
out.append(f'<path d="M{sx},{sy - 9} V{sy + 9} M{sx - 6.5},{sy - 2.5} H{sx + 6.5}" stroke="#f3d38c" stroke-width="2.6" stroke-linecap="round"/>')
out.append('</svg>')
open('client/simple/static/img/whatsnew/shared-keys.svg', 'w').write('\n'.join(out))
print('wrote client/simple/static/img/whatsnew/shared-keys.svg')
