# Mountain View through time

Interactive historical map of Mountain View, California, from the 1770s to the 2020s.

Serve the repo root and open `mountain-view-through-time/` in a browser (the map engine is in `../shared/history-map/`, and the street data does not load from `file://`):

    python3 -m http.server

- `index.html`: stories, places, lines, sources and settings, and the few drawings only this city has
- `shapes.js`: the shapes: lines, land by period, city limits, neighbourhoods, 1876 landowners and building outlines
- [`../shared/history-map/`](../shared/history-map/): the map itself: timeline, drawing, cards, narration. Changes there also reach the other history maps
- `data/`: readable lists of landmarks, sources, roads, streets, parks and schools (regenerate from the repo root with `node shared/history-map/tools/export_data.js mountain-view-through-time`)
- `streets.json`: streets, extra rail and creek lines, each with the first period it is drawn
- `places.json`: today's parks and schools
- `survey-*.webp`: USGS survey sheets
- `photos/`: pictures shown in the cards (credits are in the cards)
- `tools/`: the scripts behind the wider map. `export.py` (survey sheets from the USGS historical topo service), `osm.py` (OpenStreetMap download), `streets.py` (street dates), `land.py` (land colours in the margins), `build.py` (applies them to the page). They are a record of the method and expect a working folder with `site/` and `wide/`. Most were written when everything was in one `index.html`, so those that edit shapes need pointing at `shapes.js` before they are used again.

Street, creek, park and school data are from OpenStreetMap, © OpenStreetMap contributors, under the ODbL. Street dates are estimates.

Narration: the speaker button reads each period during play, with the device's voice or with recordings in `narration/` (type, voice, accent and speed are chosen with the Voice button). The recordings are synthetic speech from the Kokoro-82M model (Apache 2.0), in four British and American voices, made by `../shared/history-map/tools/narrate.mjs`; run it again after editing the story.
