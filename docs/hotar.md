# What Ocina takes from Hotar

Places and units are Hotar's. Ocina has no list of villages of its own.

- A place is a Hotar id: `siruta:135155`, `rohgis:004225`, or `h:sat-…` for a village of 1831 that has not been found. A unit is
  `h:plasa-jilava-ialomita`, `h:judet-ialomita`.
- Published at `https://www.costinfl.dev/hotar/data/`: `index.json` lists the files, `links.json` says which ids are the same place.
  An id never disappears: if it is replaced, `moved` or `absorbed` in `links.json` says by what. **Follow those before looking up an id.**
- `site/resolve.js` in Hotar answers which units a place was in on a day. It has no imports, so it can be copied. Copy it, do not change it.
- Dates are written as in Hotar's [data-format.md](https://github.com/costinfl/hotar/blob/main/docs/data-format.md).
- About 800 villages of 1831 have no point on the map yet. When Hotar finds one, its `h:sat-…` id moves to the real one.
- To ask for a change in Hotar, open an issue there. Do not correct Hotar's data here.
