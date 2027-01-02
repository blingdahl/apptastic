# Taipei through time

Interactive historical map of Taipei and New Taipei, from the river villages of the 1700s to the 2020s. Live at https://blingdahl.github.io/apptastic/taipei-through-time/

To run it locally, serve the repo root (not this folder, because the map engine is in `../shared/history-map/`):

    python3 -m http.server

- `index.html`: the page, which only loads the files below
- `taipei.js`: everything written: periods and stories, roads and rail, places, sources
- `shapes.js`: the shapes: lines, rivers, hills, built-up land by period, metro stations (made by `tools/build_shapes.py`)
- `newtaipei.js`: New Taipei's coast, rivers, hills, towns, boundaries and lines (made by `tools/build_newtaipei.py` from OpenStreetMap)
- `migration.js`: who moved where (yearly totals, origins and destinations, movements from the Stone Age on) and who ruled
- `maps.js`: the old maps offered for each period in the survey view, best first, with their holders, licences and sources. Most are shown live from Academia Sinica, Taipei City or NLSC, because their terms allow showing them but not copying them here.
- `photos.js`, `photos/`: pictures for the place cards, resized from Wikimedia Commons. Author and licence are shown on each card and listed in `data/pictures.csv`.
- `survey-*.webp`: the old maps, lined up with the drawn map
- `data/`: readable lists of places, lines, population and sources. Run `node tools/export_data.js` after changing `taipei.js`. It also stops with an error if a citation points at a source that is not listed.
- `tools/`: the scripts behind the shapes. They are a record of the method and expect a working folder with the map images, which are not in the repo. Order: `rivers.py`, `land2.py` (uses `land.py`), `routes.py`, `roads2.py`, `build_geo.py`, `sheets.py`, `build_shapes.py`, then `land_live.py`, which adds the 1950s and 1980s land from screenshots of the live 1955 and 1989 maps.

## What is approximate

- Outside the old city, New Taipei's shapes are today's, and its towns before the 1990s are rough circles round each old centre. Old maps cover the old city only.
- Migration counts are household registrations, so they miss people who moved without re-registering, and leave out foreign nationals. Arrivals start in 1968 and departures in 2011.
- The city and county flows are for February 2025 to January 2026 (January 2025 is not published). In that table a row's `move_in_place` is where people went.
- Arrows show direction, not routes.
- Built-up land was picked out by computer from each old map, and partly by eye for the 1970s. Edges are good to roughly 100 to 200 metres. The 1950s are the 1945 map, which covers the inner city only, with the red building blocks of the 1955 topographic map added; that map marks dense blocks only. The 1980s are the town tint of the 1989 topographic map. Both were picked out from the live map tiles in the app's survey view (`tools/land_live.py`).
- The 1900s and 1910s both use the 1904 survey. The 1919 street map was tried, but its built-up blocks are too faint to pick out reliably.
- Rivers before 1904 use the 1904 survey. Hills are the same in every period.
- The city limits are today's, traced by eye, and run off the map in the east and south. Older limits are not drawn.
- Only main roads are drawn.
- The history comes mostly from Wikipedia, in English and Chinese, and was not checked against archives.

## Credits and licences

- Old maps in the survey view: each one's holder and licence are on the map and listed in the Sources tab and `data/old_maps.csv`.
  - Academia Sinica, Center for GIS, RCHSS: [Taipei](https://gis.sinica.edu.tw/taipei/) and Taiwan historical map tiles, [CC BY-NC](https://iptt.sinica.edu.tw/shares/1121), shown live.
  - Taipei City Government, Department of Urban Development: city aerial photos 1945 to 2025, shown live from the city's server and not copied, as its [tile service terms](https://www.historygis.udd.gov.taipei/urban/map/doc/臺北市政府都市發展局WMTS圖磚服務介接說明.pdf) require.
  - National Land Surveying and Mapping Center: today's e-Map and aerial photos, shown live with credit, under its [terms](https://maps.nlsc.gov.tw/pro/use_clause.jsp).
- Saved old maps of 1904, 1921, 1945, 1966 and 1974 (the ones that work offline): Center for GIS, RCHSS, Academia Sinica, from [Taipei historical maps](https://gis.sinica.edu.tw/taipei/), [CC BY-NC](https://iptt.sinica.edu.tw/shares/1121). They may not be used commercially. They have been cropped, joined and resized, and the 1945 sheet is laid over a faded 1921 one.
- Today's roads, rivers, parks, metro and place positions: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.
- Migration counts: Taipei City Statistical Yearbook, and the Department of Household Registration (Open Government Data License).
