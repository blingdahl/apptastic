# Taipei through time

Interactive historical map of Taipei, from the river villages of the 1700s to the 2020s. Live at https://blingdahl.github.io/apptastic/taipei-through-time/

To run it locally, serve the repo root (not this folder, because the map engine is in `../shared/history-map/`):

    python3 -m http.server

- `index.html`: the page, which only loads the files below
- `taipei.js`: everything written: periods and stories, roads and rail, places, building outlines, sources
- `shapes.js`: the shapes: lines, rivers, hills, built-up land by period, metro stations (made by `tools/build_shapes.py`)
- `survey-*.webp`: the old maps, lined up with the drawn map
- `data/`: readable lists of places, lines, population and sources. After changing `taipei.js`, run `node shared/history-map/tools/export_data.js taipei-through-time` from the repo root. It also stops with an error if a citation points at a source that is not listed.
- `tools/`: the scripts behind the shapes. They are a record of the method and expect a working folder with the map images, which are not in the repo. Order: `rivers.py`, `land2.py` (uses `land.py`), `routes.py`, `roads2.py`, `build_geo.py`, `sheets.py`, `build_shapes.py`.

## What is approximate

- Built-up land was picked out by computer from each old map, and partly by eye for the 1970s and 1980s. Edges are good to roughly 100 to 200 metres. The 1950s use the 1945 map, which covers the inner city only.
- Rivers before 1904 use the 1904 survey. Hills are the same in every period.
- The city limits are today's, traced by eye, and run off the map in the east and south. Older limits are not drawn.
- Only main roads are drawn.
- The history comes mostly from Wikipedia, in English and Chinese, and was not checked against archives.

## Credits and licences

- Old maps of 1904, 1921, 1945, 1966 and 1974: Center for GIS, RCHSS, Academia Sinica, from [Taipei historical maps](https://gis.sinica.edu.tw/taipei/), [CC BY-NC](https://iptt.sinica.edu.tw/shares/1121). They may not be used commercially. They have been cropped, joined and resized, and the 1945 sheet is laid over a faded 1921 one.
- Today's roads, rivers, parks, metro and place positions: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.
