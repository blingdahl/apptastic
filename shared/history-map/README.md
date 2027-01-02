# history-map

The engine behind the "through time" maps. A city page brings its own periods, shapes, places and sources. This folder draws them: timeline and play button, narration, panning and zooming, land, roads and pins, name placement, cards with sources, the story panel, the layer menu and the map key.

Used by [Mountain View through time](../../mountain-view-through-time/), where it began, and [Taipei through time](../../taipei-through-time/).

- `history-map.js`: defines `HistoryMap.start(city)`, `HistoryMap.projector(west, north, unitsPerDegree)` (its `.back` goes from map units to latitude and longitude), and `HistoryMap.spoken` and `HistoryMap.clip`, which the recorder uses
- `history-map.css`: the look
- `tools/`: scripts that work on any map. Run them from the repo root:
  - `node shared/history-map/tools/export_data.js taipei-through-time` writes readable lists to the map's `data/` folder. It stops if a story, place or line names a source or shape that does not exist, or if two places share an id. Run it after every change to a map's content. A map can add lists of its own in `tools/extra_data.js`, as Taipei does for migration and pictures.
  - `tools/narrate.mjs` records the stories with Kokoro. See Narration below.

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
  toLatLon,                         // [x, y] in map units to [latitude, longitude], for the data export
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

### Building outlines

`outlines` draws buildings that come and go. Each entry belongs to a place in `MARKS`, and tapping it opens that place's card.

```js
outlines: [{
  mark: 'intuit', colour: '#1b6ec2', edge: '#0b2f57',
  shapes: [{f: 14, t: 17, p: '400.0,326.2 401.5,312.7 406.5,313.2'}],  // first period, last period, points
  label: 'Intuit campus',                                              // needs a box to sit on
  boxes: [{f: 14, t: 17, p: [396, 308.7, 426.3, 336.4]}],              // dashed box: left, top, right, bottom
  notes: [{f: 14, t: 14, text: 'about 270,000 sq ft by 1999'}],
}]
```

`label`, `boxes` and `notes` are optional. So are `opacity`, `line` (edge width), `dash`, and `under: true`, which draws the outline below the roads. A single shape can have its own `opacity`.

### Other settings

Optional: `sheetBox` (where the old maps sit, if they cover only part of the frame), `sheetShift` (`{1899: [26, -32]}` moves one old map to line it up, in map units), `peopleExtra(api, cite)` (HTML under the population chart), `pop.other` with `pop2` on each step (a second place on the chart, dashed), `then` (older city limits), `hoods`, `streetsUrl`, `placesUrl`, `elev`, `streetInfo`, `streetWay`, `spotsExtra`, `spotShape`, `roadName`, `until`, `agri`, `defs`, `keyExtra`, `alwaysNamed`, `mainRoad`, `pinNamesFrom`.

For drawings of your own, `extras(api)`, `waysExtra(api)` and `waterExtra(api)` return SVG. `api` gives the current state (`i`, `on`, `sel`, `mode`, `k`, `G`) and a few helpers. Give a shape `data-mark="id"` to open a place, or `data-x="kind:3"` to open `cards.kind(3)`.

## Narration

The speaker button reads each period aloud during play. This is the narration written for Mountain View, unchanged:

- The built-in voice comes from the browser, British if there is one. The Voice button picks another voice or a speed. The choices are remembered separately for each map, under its `id`.
- Recordings are optional. Pass `recordings: {British: {bf_emma: 'Emma (female)'}}` and put the files in `narration/<voice>/` next to the page, which `tools/narrate.mjs` makes. Without `recordings` the Kokoro choice is not shown. Taipei has none yet.
- To record, you need a Mac. In an empty folder run `npm install kokoro-js`, then `node <repo>/shared/history-map/tools/narrate.mjs <repo>/taipei-through-time`. Only new or changed periods are recorded. Add `--list` to see what is missing.

Source numbers are left out of what is read, so write paragraphs that sound right without them.

## Who changes what

- Changes to the map itself (drawing, cards, timeline, narration) belong here and reach every map.
- Stories, shapes, places and sources stay in each map's own folder.
