# aa-babalmandab

Anadolu interactive 3D explainer. English at `/`, Arabic at `/ar/`. Static site: no server, no database.

- `src/figures.py`: every number that can go out of date, with its date and source.
- `src/en.py`: text. A second language is a copy with the same keys (`src/ar.py`).
- `src/story.py`: camera positions, routes, markers and the links to the two sister pages.
- `src/main.js`, `glsl.js`, `ship.js`: the 3D engine, identical in aa-hormuz, aa-redsea-ports and aa-babalmandab.
- `src/map/`, `data/`: coastline (GSHHG) and depth zones, borders, cities (Natural Earth), made by `src/prep.py`.

Build: `cd src && npm install && python3 build.py`

`embed-en.html` and `embed-ar.html` are the codes for the AA CMS page. If text below the 3D scene changes, its height changes: make the code again and save it again.
