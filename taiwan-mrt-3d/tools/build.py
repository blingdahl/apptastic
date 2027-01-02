#!/usr/bin/env python3
"""Build data/network.json, data/stations.csv, data/lines.csv and index.html from OpenStreetMap.

    python3 tools/build.py [cache_dir]

Raw Overpass responses are cached in cache_dir (default: .cache/, not committed).
"""
import csv, json, math, sys, urllib.parse, urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / '.cache'
QUERIES = {
    'osm': '''[out:json][timeout:180];
area["ISO3166-1"="TW"][admin_level=2]->.tw;
rel(area.tw)[type=route][route~"^(subway|light_rail|monorail|tram)$"]->.r;
.r out body;
node(r.r); out body;
way(r.r); out tags geom;''',
    'geo': '''[out:json][timeout:180];
way[natural=coastline](21.8,119.9,25.4,122.1); out geom;
way[waterway=river][name~"^(淡水河|基隆河|新店溪|大漢溪|大汉溪|景美溪|愛河|高屏溪|大里溪|旱溪|南崁溪|二仁溪|後勁溪|大甲溪|大肚溪|烏溪|筏子溪)$"]; out geom;''',
    # Stops that some route relations leave out.
    'extra': '''[out:json][timeout:90];
node[railway~"^(tram_stop|station|stop)$"][ref~"^V(0[1-9]|1[01]|2[6-8])$"](25.15,121.38,25.24,121.47); out body;''',
}

# id, English name, Chinese name, code, colour, system, region, OSM route relations
LINES = [
    ('br', 'Wenhu (Brown) Line', '文湖線', 'BR', '#b5651d', 'Taipei Metro', 'taipei', [447449, 4264892]),
    ('r', 'Tamsui–Xinyi (Red) Line', '淡水信義線', 'R', '#e3002c', 'Taipei Metro', 'taipei', [3343808, 5378981, 5633242, 9439377, 2665129, 9437206]),
    ('g', 'Songshan–Xindian (Green) Line', '松山新店線', 'G', '#009e60', 'Taipei Metro', 'taipei', [447471, 4250356, 4250357, 9437777, 4250380, 4250381]),
    ('o', 'Zhonghe–Xinlu (Orange) Line', '中和新蘆線', 'O', '#f8a81c', 'Taipei Metro', 'taipei', [4250352, 4250353, 4250354, 4250355]),
    ('bl', 'Bannan (Blue) Line', '板南線', 'BL', '#1a7fd4', 'Taipei Metro', 'taipei', [199038, 9437776]),
    ('y', 'Circular (Yellow) Line', '環狀線', 'Y', '#ffd900', 'New Taipei Metro', 'taipei', [3322093, 8165684]),
    ('lb', 'Sanying Line', '三鶯線', 'LB', '#6db7d0', 'New Taipei Metro', 'taipei', [5341250, 21066080]),
    ('v', 'Danhai Light Rail', '淡海輕軌', 'V', '#f59a9a', 'New Taipei Metro', 'taipei', [5990742, 9154523, 9154524, 13611116]),
    ('k', 'Ankeng Light Rail', '安坑輕軌', 'K', '#c3b091', 'New Taipei Metro', 'taipei', [15443525, 15443526]),
    ('a', 'Taoyuan Airport MRT', '桃園機場捷運', 'A', '#8e5bb5', 'Taoyuan Metro', 'taoyuan', [2108764, 6937083, 8487050, 8487062, 21376294, 21376295, 21381830]),
    ('tc', 'Taichung Green Line', '臺中捷運綠線', 'TG', '#8cc63f', 'Taichung Metro', 'taichung', [11330355, 11330356]),
    ('kr', 'Kaohsiung Red Line', '高雄紅線', 'KR', '#ff4d5a', 'Kaohsiung Metro', 'kaohsiung', [4174828, 6825396]),
    ('ko', 'Kaohsiung Orange Line', '高雄橘線', 'KO', '#ff8c1a', 'Kaohsiung Metro', 'kaohsiung', [4174827, 6825570]),
    ('kc', 'Kaohsiung Circular Light Rail', '高雄環狀輕軌', 'C', '#3ecf8e', 'Kaohsiung Metro', 'kaohsiung', [6826886, 6826887]),
]

LAT0, LON0 = 23.8, 121.0
KX = 111.32 * math.cos(math.radians(LAT0))
KY = 110.9


def xy(lat, lon):
    """Kilometres east and north of the island's centre."""
    return ((lon - LON0) * KX, (lat - LAT0) * KY)


def fetch(name):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f'{name}.json'
    if not path.exists():
        req = urllib.request.Request(
            'https://overpass-api.de/api/interpreter',
            data=urllib.parse.urlencode({'data': QUERIES[name]}).encode(),
            headers={'User-Agent': 'transit-map-builder/1.0'})
        path.write_bytes(urllib.request.urlopen(req, timeout=250).read())
    return json.loads(path.read_text())['elements']


def simplify(pts, tol):
    """Douglas-Peucker on (x, y, ...) points."""
    if len(pts) < 3:
        return pts
    keep = {0, len(pts) - 1}
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        ax, ay, bx, by = *pts[i][:2], *pts[j][:2]
        dx, dy = bx - ax, by - ay
        length = math.hypot(dx, dy)
        best, at = tol, None
        for k in range(i + 1, j):
            px, py = pts[k][0] - ax, pts[k][1] - ay
            d = abs(px * dy - py * dx) / length if length else math.hypot(px, py)
            if d > best:
                best, at = d, k
        if at is not None:
            keep.add(at)
            stack += [(i, at), (at, j)]
    return [pts[k] for k in sorted(keep)]


def level_m(tags):
    """Schematic track height in metres from OSM tunnel / bridge / layer tags."""
    try:
        layer = int(float(tags.get('layer', '0').split(';')[0]))
    except ValueError:
        layer = 0
    if tags.get('tunnel') not in (None, 'no') or layer < 0:
        return -18 * min(max(abs(layer), 1), 4)
    if tags.get('bridge') not in (None, 'no') or layer > 0:
        return 14 * min(max(layer, 1), 4)
    return 0


def profile(geom, height, ends):
    """Resample a way every 60 m, ramping over 250 m to the height shared with its neighbours."""
    pts = [xy(p['lat'], p['lon']) for p in geom]
    dist = [0]
    for a, b in zip(pts, pts[1:]):
        dist.append(dist[-1] + math.dist(a, b))
    total = dist[-1]
    ramp = min(0.25, total / 2) or 1
    out, seg = [], 0
    n = max(1, math.ceil(total / 0.06))
    for s in range(n + 1):
        d = total * s / n
        while seg < len(pts) - 2 and dist[seg + 1] < d:
            seg += 1
        span = dist[seg + 1] - dist[seg]
        t = (d - dist[seg]) / span if span else 0
        x = pts[seg][0] + (pts[seg + 1][0] - pts[seg][0]) * t
        y = pts[seg][1] + (pts[seg + 1][1] - pts[seg][1]) * t
        h = height
        if d < ramp:
            h = ends[0] + (height - ends[0]) * d / ramp
        elif total - d < ramp:
            h = ends[1] + (height - ends[1]) * (total - d) / ramp
        out.append((x, y, h))
    return out


def round_pts(pts):
    return [[round(p[0], 3), round(p[1], 3)] + ([round(p[2])] if len(p) > 2 else []) for p in pts]


def thin(pts):
    """Drop collinear points without losing changes in height."""
    out, start = [], 0
    for i in range(1, len(pts)):
        if i == len(pts) - 1 or abs(pts[i + 1][2] - 2 * pts[i][2] + pts[i - 1][2]) > 0.5:
            out += simplify(pts[start:i + 1], 0.012)[(1 if out else 0):]
            start = i
    return out or pts


def chains(ways):
    """Join ways end to end, in relation order, into continuous paths."""
    result, cur = [], []
    for nodes, pts in ways:
        if not cur:
            cur, ids = list(pts), [nodes[0], nodes[-1]]
            continue
        if nodes[0] == ids[1]:
            cur += pts[1:]; ids[1] = nodes[-1]
        elif nodes[-1] == ids[1]:
            cur += pts[::-1][1:]; ids[1] = nodes[0]
        elif nodes[0] == ids[0]:
            cur = cur[::-1] + pts[1:]; ids = [ids[1], nodes[-1]]
        elif nodes[-1] == ids[0]:
            cur = cur[::-1] + pts[::-1][1:]; ids = [ids[1], nodes[0]]
        else:
            result.append(cur); cur, ids = list(pts), [nodes[0], nodes[-1]]
    if cur:
        result.append(cur)
    return result


def length(path):
    return sum(math.dist(a[:2], b[:2]) for a, b in zip(path, path[1:]))


def clean_name(tags):
    en = (tags.get('name:en') or '').strip()
    if not en.lower().endswith('main station'):
        en = en.removesuffix(' Station')
    zh = (tags.get('name:zh') or tags.get('name') or '').strip()
    if len(zh) > 2 and not zh.endswith('車站'):
        zh = zh.removesuffix('站')
    return en.replace('main station', 'Main Station') or zh, zh


def build():
    elements = fetch('osm')
    rel = {e['id']: e for e in elements if e['type'] == 'relation'}
    node = {e['id']: e for e in elements if e['type'] == 'node'}
    way = {e['id']: e for e in elements if e['type'] == 'way'}
    extra = fetch('extra')

    lines, stations = [], []
    for lid, en, zh, code, colour, system, region, rels in LINES:
        missing = [r for r in rels if r not in rel]
        if missing:
            print('warning: relations gone from OSM', lid, missing)
        rels = [r for r in rels if r in rel]
        track_ids = {}
        for r in rels:
            for m in rel[r]['members']:
                w = way.get(m['ref']) if m['type'] == 'way' and m['role'] == '' else None
                if w and 'railway' in w['tags'] and w['tags']['railway'] != 'platform':
                    track_ids[w['id']] = w
        ends = defaultdict(list)
        for w in track_ids.values():
            for n in (w['nodes'] if 'nodes' in w else []):
                pass
        # Overpass "out tags geom" omits node ids, so ways are joined by coordinates.
        key = lambda p: (p['lat'], p['lon'])
        for w in track_ids.values():
            for p in (w['geometry'][0], w['geometry'][-1]):
                ends[key(p)].append(level_m(w['tags']))
        tracks = {}
        for wid, w in track_ids.items():
            e = [sum(ends[key(p)]) / len(ends[key(p)]) for p in (w['geometry'][0], w['geometry'][-1])]
            tracks[wid] = profile(w['geometry'], level_m(w['tags']), e)
        all_pts = [p for t in tracks.values() for p in t]

        # Train paths: the longest continuous run of each branch.
        paths = []
        for r in rels:
            seq = [([key(way[m['ref']]['geometry'][0]), key(way[m['ref']]['geometry'][-1])], tracks[m['ref']])
                   for m in rel[r]['members'] if m['type'] == 'way' and m['ref'] in tracks]
            paths += chains(seq)
        paths.sort(key=length, reverse=True)
        chosen = []
        for p in paths:
            if length(p) < 0.8:
                continue
            samples = p[::max(1, len(p) // 20)]
            covered = sum(any(math.dist(s[:2], q[:2]) < 0.15 for c in chosen for q in c) for s in samples)
            if covered / len(samples) < 0.6:
                chosen.append(p)

        found = {}
        stop_nodes = [node[m['ref']] for r in rels for m in rel[r]['members']
                      if m['type'] == 'node' and m['role'].startswith('stop') and m['ref'] in node]
        if lid == 'v':
            stop_nodes += extra
        for n in stop_nodes:
            tags = n.get('tags', {})
            name, name_zh = clean_name(tags)
            if not name:
                continue
            x, y = xy(n['lat'], n['lon'])
            refs = [s for s in tags.get('ref', '').split(';') if s.startswith(code.removeprefix('K').removeprefix('T') or code)]
            same = next((s for s in found.values() if (s['zh'] == name_zh or s['name'].lower() == name.lower())
                         and math.dist((x, y), (s['x'], s['y'])) < 0.6), None)
            if same:
                same['code'] = same['code'] or (refs[0] if refs else '')
                continue
            near = min(all_pts, key=lambda p: math.dist((x, y), p[:2]))
            found[n['id']] = {'line': lid, 'name': name, 'zh': name_zh, 'code': refs[0] if refs else '',
                              'x': round(x, 3), 'y': round(y, 3), 'h': round(near[2]),
                              'lat': round(n['lat'], 6), 'lon': round(n['lon'], 6)}
        stations += found.values()
        lines.append({'id': lid, 'name': en, 'zh': zh, 'code': code, 'color': colour, 'system': system,
                      'region': region, 'km': round(sum(length(p) for p in chosen), 1),
                      'stations': len(found),
                      'tracks': [round_pts(thin(t)) for t in tracks.values()],
                      'paths': [round_pts(thin(p)) for p in chosen]})
        print(f'{lid:3} stations={len(found):3} ways={len(tracks):4} paths={len(chosen)} km={lines[-1]["km"]}')

    # Some stops have no English name in OSM; borrow it from the same station on another line.
    english = {s['zh']: s['name'] for s in stations if s['name'] != s['zh']}
    for s in stations:
        if s['name'] == s['zh']:
            s['name'] = english.get(s['zh'], s['name'])
    print('no English name:', [s['zh'] for s in stations if s['name'] == s['zh']])

    # Coastline: join the ways into rings and keep the ones big enough to see.
    geo = fetch('geo')
    coast = [e['geometry'] for e in geo if e['tags'].get('natural') == 'coastline']
    starts = {(g[0]['lat'], g[0]['lon']): g for g in coast}
    used, rings = set(), []
    for k in list(starts):
        ring, cur = [], k
        while cur in starts and cur not in used:
            used.add(cur)
            g = starts[cur]
            ring += [xy(p['lat'], p['lon']) for p in g[:-1]]
            cur = (g[-1]['lat'], g[-1]['lon'])
        if len(ring) > 3 and cur == k and length(ring) > 12:
            half = len(ring) // 2
            rings.append(simplify(ring[:half + 1], 0.12) + simplify(ring[half:], 0.12)[1:])
    rivers = [round_pts(simplify([xy(p['lat'], p['lon']) for p in e['geometry']], 0.03))
              for e in geo if e['tags'].get('waterway') == 'river']

    data = {'source': '© OpenStreetMap contributors, ODbL', 'built': '2027-01-02',
            'units': 'x, y are km east and north of 23.8N 121.0E; h is schematic track height in metres',
            'lines': lines, 'stations': stations,
            'coast': [round_pts(r) for r in rings], 'rivers': rivers}
    (ROOT / 'data').mkdir(exist_ok=True)
    blob = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    (ROOT / 'data/network.json').write_text(blob + '\n')
    for name, rows, cols in (
            ('lines', lines, ['id', 'code', 'name', 'zh', 'system', 'color', 'stations', 'km']),
            ('stations', stations, ['line', 'code', 'name', 'zh', 'lat', 'lon', 'h'])):
        with open(ROOT / f'data/{name}.csv', 'w', newline='') as f:
            wr = csv.DictWriter(f, cols, extrasaction='ignore', lineterminator='\n')
            wr.writeheader()
            wr.writerows(rows)
    html = (ROOT / 'tools/template.html').read_text().replace('/*DATA*/null', blob.replace('</', '<\\/'))
    order = (ROOT / 'data/station-order.json').read_text()
    html = html.replace('/*ORDER*/null', order.strip())
    icon = 'data:image/svg+xml,' + urllib.parse.quote((ROOT / 'icon.svg').read_text())
    html = html.replace('/*ICON*/', icon)
    (ROOT / 'index.html').write_text(html)
    print('stations', len(stations), 'rings', len(rings), 'bytes', len(html.encode()))


if __name__ == '__main__':
    build()
