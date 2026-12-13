import csv
from itertools import product
from math import cos, radians
from pathlib import Path

from pyproj import Geod

EARTH = Geod(ellps='WGS84')
DUDGEON = (57 / 60 + 15 / 3600, 53 + 14 / 60 + 36 / 3600)
CROMER = (1 + 18.990 / 60, 52 + 55.482 / 60)
HOURS = 125 / 60
PASS = 0.75


def move(origin, bearing, distance):
    return EARTH.fwd(*origin, bearing, distance * 1852)[:2]


def polar(origin, point):
    bearing, _, metres = EARTH.inv(*origin, *point)
    return metres / 1852, bearing % 360


START = move(DUDGEON, 140.625 - 16.75, 28)
ALTERNATE = move(CROMER, 90 - 16.75, 10.5)


def route(start=START, speed=9, minutes=104, west=15.9):
    turn = move(start, 337.5 - west, speed * minutes / 60)
    return start, turn, move(turn, 331.875 - west, 2 * (125 - minutes) / 60)


def read(name):
    with Path('evidence', name).open(encoding='utf-8') as source:
        return list(csv.DictReader(source))


def contacts():
    return {row['id']: move(DUDGEON, float(row['bearing_true']), float(row['range_nm']))
            for row in read('contacts.csv') if row['range_nm']}


def minimum(gap):
    return max(0, gap - PASS) / HOURS


def report():
    ships = read('ships.csv')
    for group in [[row for row in ships if row['year'] == '1884'], ships]:
        print(len(group), 'ships; Dudgeon:', [row['ship'] for row in group if row['dudgeon'] == '1'])
        print('28/54/36:', [row['ship'] for row in group if row['bores_stroke_in'] == '28-54-36'])
    sites = contacts()
    print('Separation (km): %.2f' % (polar(sites['9504'], sites['9293'])[0] * 1.852))
    print('Start estimates apart (nm): %.2f' % polar(START, ALTERNATE)[0])
    print('Distance through water (nm): %.2f' % ((104 * 9 + 21 * 2) / 60))
    cases = list(product((START, ALTERNATE), (8.5, 9, 9.5), (103, 104, 105), (15, 15.9, 17)))
    ends = [route(*case)[-1] for case in cases]
    for number in ('9293', '9504'):
        point = sites[number]
        distance, bearing = polar(DUDGEON, point)
        gap, direction = polar(route()[-1], point)
        trials = [minimum(polar(end, point)[0]) for end in ends]
        free = minimum(polar(START, point)[0] - 16.3)
        print(f'{number}: {distance:.2f} nm at {bearing:.1f}°T; residual {gap:.2f} nm at {direction:.1f}°T')
        print(f'  minimum kt {minimum(gap):.2f}; alternate {minimum(polar(route(ALTERNATE)[-1], point)[0]):.2f}; grid {min(trials):.2f}–{max(trials):.2f}')
        print(f'  even with free heading: {free:.2f} kt; minimum westward component {minimum(gap*cos(radians(direction-270))):.2f} kt')
    print('9504 has smaller residual:', sum(polar(end, sites['9504'])[0] < polar(end, sites['9293'])[0] for end in ends), '/', len(ends))
    rows = read('contacts.csv')
    reachable = [row for row in rows if minimum(float(row['gap_nm'])) <= 3]
    print('Records:', len(rows), 'within drift allowance:', len(reachable), 'missing lengths:', sum(not row['sonar_m'] for row in reachable))
    for row in reachable:
        if 55 <= float(row['sonar_m'] or 0) <= 85:
            print(row['id'], 'named' if int(row['named']) else 'unnamed', row['sonar_m'], 'm')


if __name__ == '__main__':
    report()
