# Plan

## Agreed

- A separate app beside Hotar and Meridian, using Hotar's place ids. The name is Ocina.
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
- [x] Decide what may be published: the whole table ([NOTICE.md](NOTICE.md))
- [x] Builder: the table → estates and claims, with tests; `data/1831/holdings.csv` → `site/data/`
- [x] The kind of holder, read by rules from the words of the source (`builders/tables/kinds.csv`)
- [x] Site: map of a county coloured by kind of holder; card of a village with estate, holder as printed, families, source
- [x] The rows with `owner` in `check`, compared with the page image (2026-12-29)
- [x] The 243 rows with a point between two names, compared with the page image
- [x] Two rows that were missing in the table: Vulpeni (Romanați), Găița și Pietroiu de Jos (Ialomița)
- [x] The rows with `estate` in `check`, compared with the page image: 260
- [x] Online at https://www.costinfl.dev/ocina/, updated by `.github/workflows/pages.yml`
- [ ] Crimean Tatar, Romani and the other translations read by a speaker

### 2. Holders
- [x] Split `owner_as_printed` into holders, with rank and relation (`builders/holders.py`)
- [x] The holders marked `unsure`, looked at one by one (`builders/tables/splits.csv`): 80 rows; 19 keep a doubt that the source does not settle
- [x] Join the same monastery, church or bishopric (`builders/tables/churches.csv`); the doubtful ones are marked
- [x] Join the same person across villages, where given name, surname and office agree (`builders/tables/people.csv`)
- [x] The doubtful people, marked as such (docs/data-format.md, "People")
- [x] Relatives among the holders named Ghica (`builders/tables/kin.csv`, from ghika.net); open: who Alecu Ghica, *căminar*, and *vornicul* Alexandru Ghica are
- [ ] Relatives in other families, each relation with its source
- [x] Page of a holder, for the churches that are joined: its estates on the map, found by any spelling

### 3. Before and after 1831
- [ ] 1863–1864, c. 1900, 1921, 1945–1949 ([docs/sources-1831.md](docs/sources-1831.md), last part)
- [x] Holders of one village over time, from a local study: Sălciile (`data/owners/holdings.csv`); others when a source is found
- [ ] Moldavia and the other lands

### 4. Meridian
- [ ] Agree what Meridian reads, as in Hotar's `docs/meridian.md`

## Open questions
None now.
