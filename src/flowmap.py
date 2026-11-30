"""Generate the placeholder user-flow map (node-and-branch form after reference 13, Siqi / Maxi 3D)
and put it into template.html at <!--FLOWMAP-->. Rerun after changing labels or layout."""
W, H = 130, 26
R = 8  # Radius aller Ecken der Verbindungen
out = []
DASH = ' stroke-dasharray="3 3"'
TIP = ' marker-end="url(#fm-tip)"'


def node(cx, cy, label, kind='screen', w=W, detail=None):
    fill, stroke, ink = {'entry': ('none', 'var(--page-accent,#475F7E)', '#1A1A1A'), 'area': ('var(--page-accent,#475F7E)', 'var(--page-accent,#475F7E)', '#fff'),
                         'screen': ('var(--flow-fill,#cbd6e5)', 'var(--accent-orange,#809BBC)', '#1A1A1A')}[kind]
    weight = 600 if kind == 'area' else 500
    if detail:
        out.append(f'<g class="fm-detail" tabindex="0" role="img" aria-label="{label}: {detail}"><title>{detail}</title>')
    out.append(f'<rect x="{cx - w / 2}" y="{cy - H / 2}" width="{w}" height="{H}" rx="7" style="fill:{fill};stroke:{stroke}" stroke-width="1.2"/>'
               f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-size="11.5" font-weight="{weight}" fill="{ink}">{label}</text>')
    if detail:
        out.append('</g>')


def box(x, y, w, h):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" style="stroke:#6f6f6f" stroke-width="1.2"/>')


def line(pts, dash=False, arrow=False):
    from math import hypot
    d = f'M{pts[0][0]} {pts[0][1]}'
    for (px, py), (x, y), (nx, ny) in zip(pts, pts[1:], pts[2:]):
        a, b = hypot(px-x, py-y), hypot(nx-x, ny-y)
        if not a or not b:
            continue
        r = min(R, a/2, b/2)
        d += f' L{x+(px-x)*r/a:.2f} {y+(py-y)*r/a:.2f} Q{x} {y} {x+(nx-x)*r/b:.2f} {y+(ny-y)*r/b:.2f}'
    d += f' L{pts[-1][0]} {pts[-1][1]}'
    color = 'var(--page-accent,#475F7E)' if dash or arrow else '#6f6f6f'
    out.append(f'<path d="{d}" fill="none" style="stroke:{color}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"{DASH if dash else ""}{TIP if arrow else ""}/>')


def label(x, y, t):
    out.append(f'<text x="{x}" y="{y}" font-size="10.5" style="fill:var(--page-accent,#475F7E)" font-weight="600">{t}</text>')


# Raster: Spalten im Abstand 190 um die Mitte 500, Zeilen mit gleichem Abstand 22, Stapel mit Abstand 36 (10 zwischen den Knoten)
HX = 500
COLS = [120, 310, 500, 690, 880]
G = 22
node(HX, 20, 'Start', 'entry')
line([(HX, 33), (HX, 55)])
out.append('<path d="M496.5 57.3 Q500 55 503.5 57.3 L528.5 73.7 Q532 76 528.5 78.3 L503.5 94.7 Q500 97 496.5 94.7 L471.5 78.3 Q468 76 471.5 73.7 Z" fill="#DCDCE3" style="stroke:var(--page-accent,#475F7E)" stroke-width="1.2"/>'
           '<text x="500" y="80" text-anchor="middle" font-size="10.5" fill="#1A1A1A">Account?</text>')
line([(HX, 97), (HX, 119)], arrow=True); label(506, 112, 'yes')
line([(532, 76), (623, 76)], arrow=True); label(556, 70, 'no')
node(690, 76, 'Sign up')
line([(690, 89), (690, 132), (567, 132)], arrow=True)
node(HX, 132, 'Home', 'entry', detail='Start screen. Choose one of the five areas.')
BUS = 167
for x, t in zip(COLS, ['Area A', 'Area B', 'Area C', 'Area D', 'Area E']):
    line([(HX, 145), (HX, BUS), (x, BUS), (x, 189)] if x != HX else [(HX, 145), (HX, 189)])
    node(x, 202, t, 'area')
ROW1 = 250          # erste Zeile unter den Bereichen (Mitte)
SUB = 226           # Abzweig unter den Bereichen
TICK = 12
def tree(cx, top_from, items, w=110, ticks_from=None):
    """Liste mit Klammer links: Knoten mittig auf cx, Klammer bx, Abzweig kommt von (ex, ey)."""
    bx = cx - w / 2 - TICK
    ys = [ROW1 + i * 36 for i in range(len(items))] if ticks_from is None else [ticks_from + i * 36 for i in range(len(items))]
    return bx, ys
# A: zwei Seiten nebeneinander, die zweite öffnet drei Optionen
line([(120, 215), (120, SUB), (65, SUB), (65, ROW1 - 13)]); line([(120, SUB), (175, SUB), (175, ROW1 - 13)])
node(65, ROW1, 'Profile', w=100); node(175, ROW1, 'Settings', w=100)
y0 = ROW1 + 13 + G + 13   # erste Option
ys = [y0 + i * 36 for i in range(3)]; bx = 175 - 55 - TICK
line([(175, ROW1 + 13), (175, ROW1 + 26), (bx, ROW1 + 26), (bx, ys[-1]), (bx + TICK, ys[-1])])
for y in ys[:-1]: line([(bx, y), (bx + TICK, y)])
for y, t in zip(ys, ['Option 1', 'Option 2', 'Option 3']): node(175, y, t, w=110)
# B: Liste
ys = [ROW1 + i * 36 for i in range(3)]; bx = 310 - 55 - TICK
line([(310, 215), (310, SUB), (bx, SUB), (bx, ys[-1]), (bx + TICK, ys[-1])])
for y in ys[:-1]: line([(bx, y), (bx + TICK, y)])
for y, t in zip(ys, ['List', 'Status', 'Comment']): node(310, y, t, w=110)
# C: vier Aktionen im Rahmen, danach Details, Ergebnis, Ende
ys = [ROW1 + 8 + i * 36 for i in range(4)]
line([(HX, 215), (HX, ROW1 - 13)]); box(HX - 63, ROW1 - 13, 126, ys[-1] + 13 + 8 - (ROW1 - 13))
for y, t in zip(ys, ['Action 1', 'Action 2', 'Action 3', 'Action 4']): node(HX, y, t, w=110)
cb = ys[-1] + 13 + 8
DET = cb + G + 13
line([(HX, cb), (HX, DET - 13)], arrow=True)
node(HX, DET, 'Details', detail='Review the selected item before saving.')
SAVE = DET + 26 + G
line([(HX, DET + 13), (HX, SAVE - 13)], arrow=True)
node(HX, SAVE, 'Save result')
END = SAVE + 13 + G + 13
line([(HX, SAVE + 13), (HX, END - 13)])
out.append(f'<circle cx="{HX}" cy="{END}" r="13" fill="none" stroke="#1A1A1A" stroke-width="1.6"/>'); label(HX + 20, END + 4, 'End')
# D: Kontakte, Anruf, drei Optionen im Rahmen, Zusammenfassung
node(690, ROW1, 'Contacts')
CALL = ROW1 + 26 + G
line([(690, ROW1 + 13), (690, CALL - 13)], arrow=True); node(690, CALL, 'Call')
dtop = CALL + 13 + G
ys = [dtop + 8 + 13 + i * 36 for i in range(3)]
line([(690, CALL + 13), (690, dtop)]); box(690 - 63, dtop, 126, ys[-1] + 13 + 8 - dtop)
for y, t in zip(ys, ['Message', 'Share screen', 'Share camera']): node(690, y, t, w=110)
db = ys[-1] + 13 + 8
SUM = db + G + 13
line([(690, db), (690, SUM - 13)], arrow=True); node(690, SUM, 'Summary')
line([(625, SUM), (595, SUM), (595, DET), (567, DET)], dash=True, arrow=True)
# E: Übersicht, vom Ergebnis aus wieder erreichbar
node(880, ROW1, 'Overview')
ROUTE = SUM + 13 + G
line([(567, SAVE), (580, SAVE), (580, ROUTE), (962, ROUTE), (962, ROW1), (947, ROW1)], dash=True, arrow=True)
VBH = END + 13 + 22
svg = ('<!--FLOWMAP:start--><svg class="flowmap" viewBox="0 0 1000 '+str(VBH)+'" role="group" font-family="\'Roboto Flex\',Arial,sans-serif" '
       'aria-label="Example user flow: users without an account sign up first. The home screen leads to five areas with screens, lists, and options. Area C leads through the detail and results screens to the end. Dashed lines connect the areas.">'
       '<defs><marker id="fm-tip" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
       '<path d="M1 1 7 4 1 7" fill="none" style="stroke:var(--page-accent,#475F7E)" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>'
       + ''.join(out) + '</svg><!--FLOWMAP:end-->')

import re
p = 'template.html'; s = open(p).read()
if '<!--FLOWMAP-->' in s:
    s = s.replace('<!--FLOWMAP-->', svg)
else:
    s = re.sub(r'<!--FLOWMAP:start-->.*?<!--FLOWMAP:end-->', lambda m: svg, s, flags=re.S)
if '.flowmap{' not in s:
    s = s.replace('.pinned-svg{', '.flowmap{display:block;width:100%;min-width:820px;height:auto}\n.flowmap-scroll{padding-bottom:6px}\n.pinned-svg{', 1)
open(p, 'w').write(s)
print('flowmap written')
