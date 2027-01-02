# Taiwan MRT in 3D

3D model of Taiwan's metro and light rail: Taipei, New Taipei, Taoyuan Airport, Taichung and Kaohsiung (14 lines). Rotate and zoom, search stations in English or Chinese, and change the height exaggeration to see tunnels and viaducts. **Live trains** shows Taipei Metro, Airport MRT and Kaohsiung Metro trains, with positions estimated from arrival countdowns (and kept moving between updates) on [TDX](https://tdx.transportdata.tw/). It fetches one system every two minutes without a key, which TDX limits to a few dozen requests a day per visitor. **Ground level view** looks along the street. Move with the on-screen arrows, the arrow keys or WASD (Q and E turn), or switch on **Drag to move**. **My location** marks where you are and names the nearest station; your position stays in your browser.

Live: https://blingdahl.github.io/apptastic/taiwan-mrt-3d/

- `index.html`: the app, with the data embedded (three.js loads from jsDelivr, so it needs internet)
- `data/lines.csv`: lines, colours, station counts and length
- `data/stations.csv`: every station per line, with code, names, coordinates and schematic height
- `data/station-order.json`: station order used for live trains, from TDX
- `data/network.json`: everything the app draws (tracks, stations, coastline, rivers)
- `tools/template.html`, `tools/build.py`: edit these, then run `python3 tools/build.py` to regenerate `index.html` and `data/`

Data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), under the ODbL, retrieved 2027-01-02.

Heights are schematic: 18 m per level underground and 14 m per level elevated, read from OpenStreetMap `tunnel`, `bridge` and `layer` tags. They are not surveyed depths. The Maokong Gondola and lines still under construction are not included. Moving trains are illustrative unless Live trains is on.
