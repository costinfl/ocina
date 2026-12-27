# Plan

## Agreed

- A separate app beside Hotar and Meridian, using Hotar's place ids. Working name: Ocina.
- From 1775, where sources exist, to 1949. No living people, no restitution.
- Stack as in Hotar: Python builders, static files, Leaflet, GitHub Actions, GitHub Pages. No server.

## Principles

1. Every statement has a source and a date. Sources that disagree are all shown.
2. A gap is shown as a gap.
3. The source's words are kept beside our reading of them.
4. People are joined only with evidence.

## Phases

### 1. The census of 1831
- [x] Read the tables and match the villages to Hotar
- [ ] **Decide what may be published** ([NOTICE.md](NOTICE.md))
- [ ] Builder: the table in `store/1831/holdings.csv` → claims, with tests
- [ ] Site: map of a county coloured by kind of holder; card of a village with estate, holder as printed, families, source
- [ ] The rows marked `check`, compared with the page

### 2. Holders
- [ ] Split `owner_as_printed` into holders, with rank and relation
- [ ] Join the same person, family or monastery across villages, each join with a reason
- [ ] Page of a holder: all estates on a date

### 3. Before and after 1831
- [ ] 1863–1864, c. 1900, 1921, 1945–1949 ([docs/sources-1831.md](docs/sources-1831.md), last part)
- [ ] Moldavia and the other lands

### 4. Meridian
- [ ] Agree what Meridian reads, as in Hotar's `docs/meridian.md`

## Open questions
- Is the name free? It has not been checked.
- Coloured by kind of holder: which kinds, when most rows do not state one and it must be read from the holder's name?
