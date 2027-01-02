# history-map

The engine behind the "through time" maps. A city page brings its own periods, shapes, places and sources. This folder draws them: timeline and play button, narration, panning and zooming, land, roads and pins, name placement, cards with sources, the story panel, the layer menu and the map key.

Used by [Mountain View through time](../../mountain-view-through-time/), where it began, and [Taipei through time](../../taipei-through-time/).

- `history-map.js`: defines `HistoryMap.start(city)`, `HistoryMap.projector(west, north, unitsPerDegree)` and `HistoryMap.ICON`
- `history-map.css`: the look

There is no build step. A change here reaches every map that uses it, so check each of them before pushing.

## Starting a new city

Copy `taipei-through-time/index.html`, then write the two data files. The page body needs only the scripts, because the engine builds the rest.

```js
HistoryMap.start({
  id: 'taipei', title: 'Taipei through time', place: 'Taipei',
  STEPS, ROUTES, MARKS, SRC, GEO,
  frame: [0, 0, 1509, 1760],        // the whole map, in map units: left, top, right, bottom
  homeBox: [390, 640, 1180, 1400],  // first view
  allBox: [0, 0, 1509, 1760],       // view after the "whole city" button
  land, landWhy, layers, text, how, pop, sheet,
});
```

Periods are numbered from 0. Every "from" and "to" below is a period number, both included.

| Data | Shape |
| --- | --- |
| `STEPS` | `{d: '1890s', t: title, p: [paragraphs], n: note, s: sheet, pop: [year, people]}`. `[id]` in a paragraph becomes a numbered source link. `s: 1904` shows `survey-1904.webp` in the survey view |
| `SRC` | `[id, title, url, note]`. Ids are letters and digits only |
| `ROUTES` | `{id, n, zh, k, b, w, r, seg, short}`. `k` is `fwy`, `exp`, `art`, `loc`, `rail`, `lrt`, `metro` (needs `colour`), `water`, `wall`, `grant` or `city`. `seg` is a list of `[name in GEO.roads, from, to, style]`, where style is empty, `trail` or `under` |
| `MARKS` | `{id, n, zh, c, ic, g, at: [x, y], f, t, w, b, r, ph}`. `c` sets the colour, `ic` the icon, `g` the layer (default `marks`), `ph` pictures |
| `GEO` | `{roads: {name: points}, land: [{class: svg path}], landOf: [land index per period], share: [percent per class, per period], city: [rings]}` |

`b` says how well something is known: `S` surveyed, `D` documented, `A` approximate. `w` is the text on the card and `r` its source ids.

| Setting | What it does |
| --- | --- |
| `land`, `fill` | Classes in drawing order: `{farm: {n: period => name, c: colour}}`. `base` names the class that fills the background (default `farm`) |
| `landWhy(c, i)` | `[text, basis, source ids]` for a tapped area |
| `layers` | `[[heading, [[id, label, on at start], ...]], ...]` |
| `sheet(i, survey)` | The line under the title |
| `pop` | Population chart and labels |
| `places` | Names written on the map: `[text, x, y, from, to, size, colour]` |
| `text`, `how` | Wording that differs by city |
| `icons`, `markColours`, `keyPlaces` | Extra icons, colours and key labels |

Optional: `sheetBox` (where the old maps sit, if they cover only part of the frame), `sheetShift` (`{1899: [26, -32]}` moves one old map to line it up, in map units), `peopleExtra(api, cite)` (HTML under the population chart), `pop.other` with `pop2` on each step (a second place on the chart, dashed), `then` (older city limits), `hoods`, `streetsUrl`, `placesUrl`, `elev`, `streetInfo`, `streetWay`, `spotsExtra`, `spotShape`, `roadName`, `until`, `agri`, `defs`, `keyExtra`, `alwaysNamed`, `mainRoad`, `pinNamesFrom`.

## Old maps by period

`maps` (optional) lets the "Survey map" view offer several old maps for each period, with a picker, a credit line on the map and a list in the Sources tab. Without it, the view shows `survey-<s>.webp` as before, so Mountain View is unchanged.

```js
maps: {
  frame: [west, north, unitsPerDegree],   // the same numbers given to HistoryMap.projector
  by: [['t1888', 's1904'], ...],          // for each period, map ids, first choice first
  intro: 'Text above the list in the Sources tab',
  list: {
    t1888: {y: '1888', n: 'Map of Taipei Prefecture', zh: '臺北府之圖', by: 'holder', lic: 'licence', r: ['sourceId'],
            url: 'https://.../{z}/{x}/{y}.png', host: 'who serves it', max: 17, box: [west, south, east, north]},
    s1904: {y: '1904', n: 'Saved copy', img: 'survey-1904.webp', s: 1904, by: 'holder', lic: 'licence', r: ['sourceId']},
  },
}
```

A map with `url` is drawn live from Web Mercator (EPSG:3857) tiles, `{z}/{x}/{y}` in any order, only inside `box` and never past `max`. For an ArcGIS image or map server that has no tiles, put `{bbox}` in an `exportImage` or `export` address instead, with `bboxSR=3857&imageSR=3857&size=256,256`: it becomes each tile's corners in metres. `shift: [x, y]` moves a live map by that many map units, like `sheetShift` does for a saved one. Use this for maps whose terms allow showing but not copying. A map with `img` is a saved sheet in the page's folder, lined up with `sheetBox` and `sheetShift[s]`.

For drawings of your own, `extras(api)`, `waysExtra(api)` and `waterExtra(api)` return SVG. `api` gives the current state (`i`, `on`, `sel`, `mode`, `k`, `G`) and a few helpers. Give a shape `data-mark="id"` to open a place, or `data-x="kind:3"` to open `cards.kind(3)`.

## Narration

The speaker button reads each period aloud during play. This is the narration written for Mountain View, unchanged:

- The built-in voice comes from the browser, British if there is one. The Voice button picks another voice or a speed. The choices are remembered separately for each map, under its `id`.
- Recordings are optional. Pass `recordings: {British: {bf_emma: 'Emma (female)'}}` and put the files in `narration/<voice>/` next to the page, as Mountain View's `tools/narrate.mjs` does. Without `recordings` the Kokoro choice is not shown. Taipei has none yet.

Source numbers are left out of what is read, so write paragraphs that sound right without them.

## Who changes what

- Changes to the map itself (drawing, cards, timeline, narration) belong here and reach every map.
- Stories, shapes, places and sources stay in each map's own folder.
