import csv
import hashlib
import io
import re
import sys
import zipfile
from pathlib import Path

from bs4 import BeautifulSoup

from voyage import DUDGEON, polar, route


def save(filename, rows):
    with Path('evidence', filename).open('w', encoding='utf-8', newline='') as target:
        writer = csv.DictWriter(target, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def degrees(value):
    whole, minutes, hemisphere = value.split()
    return (int(whole) + float(minutes) / 60) * (1 if hemisphere in 'NE' else -1)


def wrecks(path):
    print('UKHO', hashlib.sha256(path.read_bytes()).hexdigest())
    rows = []
    with zipfile.ZipFile(path) as archive:
        stream = io.TextIOWrapper(archive.open('Wrecks.txt'), encoding='latin1')
        for record in csv.DictReader(stream, delimiter='\t', quoting=csv.QUOTE_NONE):
            row = {key: value[1:-1].strip() for key, value in record.items()}
            if not row['latitude'].startswith('53 ') or not row['longitude'].endswith(' E'):
                continue
            point = degrees(row['longitude']), degrees(row['latitude'])
            distance, bearing = polar(DUDGEON, point)
            if distance > 12 or not 90 <= bearing <= 180:
                continue
            if row['wreck_id'] == '9504':
                print(re.search(r'23\.8\.96.*?TELECON\)', row['surveying_details']).group())
            target = row['wreck_id'] in ('9293', '9504')
            rows.append(dict(id=row['wreck_id'], named=int(bool(row['name'])),
                             gap_nm=round(polar(route()[-1], point)[0], 4),
                             range_nm=round(distance, 4) if target else '',
                             bearing_true=round(bearing, 3) if target else '',
                             sonar_m=row['sonar_length'], width_m=row['sonar_width']))
    save('contacts.csv', sorted(rows, key=lambda row: int(row['id'])))


def table(path):
    soup = BeautifulSoup(path.read_bytes(), 'html.parser')
    for row in soup.select('tr'):
        cells = [' '.join(cell.stripped_strings) for cell in row.find_all('td', recursive=False)]
        if len(cells) >= 2:
            yield cells, row.a


def fleet(root):
    ships = []
    for index in ['Palmer2.html', 'Palmer2WQ.html']:
        for cells, link in table(root / index):
            if cells[1] not in ('1883', '1884', '1885'):
                continue
            path = link['href']
            details = list(table(root / path))
            info = {values[0]: values[1] for values, _ in details}
            text = ' '.join(values[1] for values, _ in details)
            engine = re.search(r'([\d.]+)\s*&\s*([\d.]+)\s*x\s*([\d.]+)ins', info.get('Engines:', ''))
            ships.append(dict(year=cells[1], yard=cells[0], ship=cells[2],
                              dudgeon=int('dudgeon' in text.lower()),
                              bores_stroke_in='-'.join(engine.groups()) if engine else '',
                              source='https://www.tynebuiltships.co.uk/' + path))
    save('ships.csv', sorted(ships, key=lambda row: int(row['yard'])))


if __name__ == '__main__':
    wrecks(Path(sys.argv[1]))
    if len(sys.argv) > 2:
        fleet(Path(sys.argv[2]))
