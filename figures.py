from math import radians, sin, cos

import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

from voyage import DUDGEON, polar, route, contacts

INK = '#132f42'
TEAL = '#007466'
RUST = '#a54224'
PAPER = '#faf8f1'


def local(point):
    miles, bearing = polar(DUDGEON, point)
    return miles * sin(radians(bearing)), miles * cos(radians(bearing))


def label(east, north, text, color=INK, size=12, **kwargs):
    axis.text(east, north, text, fontsize=size, color=color, **kwargs)


figure, axis = plt.subplots(figsize=(12, 6.6), facecolor=PAPER)
figure.subplots_adjust(0, 0, 1, 1)
axis.set(xlim=(-1.7, 17.5), ylim=(-8.15, 2.41), aspect='equal')
axis.axis('off')
axis.add_patch(Wedge((0, 0), 8, -54, 0, width=1, fc='#e5d8b7'))
axis.plot([0, 15], [0, 0], lw=.7, color='#b8c3bd', ls='--')
sites = contacts()
west, east = local(sites['9293']), local(sites['9504'])
start, turn, end = map(local, route())
entry = tuple(near + .26 * (far - near) for near, far in zip(turn, start))
axis.plot(*zip(entry, turn, end), color=INK, lw=2)
for point in (west, east):
    axis.plot(*zip(point, end), color='#74858b', ls=':', lw=1.6)
for point, color, shape in [((0, 0), INK, '^'), (west, RUST, 'o'), (east, TEAL, 'o'), (end, INK, 'x')]:
    axis.plot(*point, marker=shape, color=color, ms=11, mew=2)
label(-.9, .52, 'Dudgeon', weight='bold', size=14)
label(3.1, .52, '9293  /  “Possibly”', RUST, 14, weight='bold')
label(8.4, .52, '9504  /  Unnamed', TEAL, 14, weight='bold')
for number, point, color, offset in [('9293', west, RUST, -.44), ('9504', east, TEAL, -.65)]:
    axis.plot([point[0]] * 2, [.28, point[1] + .28], color=color, lw=.9)
    label(point[0] + offset, point[1] - .75, '%.2f nm' % polar(DUDGEON, sites[number])[0], color)
label(12.55, -1.94, '22:25', weight='bold', size=14)
label(12.55, -2.37, 'Without current', size=11)
label(13.8, -6.65, 'From Haisborough', size=11, ha='center')
axis.plot([-.85, -.85], [-5.34, -4.24], lw=6, color='#d8c18c')
label(-.58, -4.65, 'The court’s estimate', size=14, weight='bold', bbox=dict(fc=PAPER, ec='none', pad=2))
label(-.58, -5.22, '7–8 nautical miles from Dudgeon', bbox=dict(fc=PAPER, ec='none', pad=2))
axis.plot([-.9, 1.1], [-6.68, -6.68], color=INK, lw=2, marker='|', ms=9)
label(1.29, -6.78, '2 nm', size=10)
label(16.15, 1.26, 'N ↑', weight='bold')
label(-.92, -7.73, 'UKHO wreck records   /   North Sea Pilot, 1889   /   Board of Trade, 1903', size=10)
label(16.8, -7.73, 'Reconstruction · not for navigation', ha='right', size=10)
figure.savefig('figures/last-miles.png', dpi=170)
