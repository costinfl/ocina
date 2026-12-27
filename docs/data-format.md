# Data format

Version 1, agreed with the owner on 2026-12-27. `site/model.js` is the reference reader. It follows Hotar: things, and dated **claims** about them, each
with a source. Sources that disagree are all kept; a gap stays a gap.

## Estates

    { "id": "o:1831-plasa-jilava-ialomita-5", "type": "moșie", "names": [], "district": "h:plasa-jilava-ialomita", "row": "c1831:plasa-jilava-ialomita-5", "scan": 127 }

An estate of 1831 is **the land of one row** of the census.

- `id` comes from the row, not from the name, so correcting a misread name does not change it. An id never changes and is never reused.
- `names`: as printed, `{ "name", "lang", "check"? }`. Empty if the book prints none; the site then says "the land at Sălciile" and invents no name.
- Two rows with one estate name are two estates until a claim with a reason joins them. A row that names several estates is one, with
  the names as printed, until it is split against the page.
- `missing`: what the book does not have, `["owner"]`, `["families"]`: a gap that is said.

## Claims

Every claim has `estate`, `claim`, `src`, and dates as in [Hotar](https://github.com/costinfl/hotar/blob/main/docs/data-format.md). The census: `from: 1831-01-01`,
`to: 1832-01-01`, both attested: true in 1831, nothing said before or after.

    { "claim": "lies", "estate": "o:1831-plasa-jilava-ialomita-5", "place": ["siruta:100772", "h:sat-colacu-plasa-jilava-ialomita"], "asPrinted": ["Patru Frați", "Colacu"], ... }
    { "claim": "held", "estate": "o:1831-plasa-jilava-ialomita-5", "asPrinted": "biv vel ban Barbu Văcărescu", ... }
    { "claim": "counted", "estate": "o:1831-plasa-jilava-ialomita-5", "families": 142, "labourers": 34, ... }
    { "claim": "kind", "estate": "o:1831-plasa-jilava-ialomita-5", "kind": "boyar", "words": ["biv vel ban"], "rule": ["rank"], "src": ["ocina-rules"], ... }

- **lies**: in these places of Hotar. The builder follows `moved` and `absorbed`; the id in the table is kept in `was` if it changed. If an old
  id has several new ones, all are given, with `check: ["place"]`.
- **held**: by whom, in the words of the source, the whole cell in one piece. `tenure: "de-a valma"` if it says
  that the land was held undivided. There is no holder id in phase 1.
- **counted**: families and labourers of the whole row, all its villages together. They are never divided among the villages.
- **kind**: what kind of holder. There are up to two, and they can disagree:
  - `src: ["catagrafie1831"]`: the kind the census prints, where it does (`boierească` → `boyar`, `mănăstirească` → `church`, `megieșească` → `free`), with its
    word in `asPrinted`;
  - `src: ["ocina-rules"]`: our reading of the holder's words, with the `words` it rests on and, for each of them, its `rule` in
    `builders/tables/kinds.csv`, where the limits of each rule are written.
  - `of`: the kinds of a `mixed` one.
- `check` stands on the claim or name it is about: `owner` on **held** and on our **kind**, `estate` on the name. It is copied from the table and only
  leaves when it leaves the table.

Later, in phase 2 and after, without changing the above: `holder` on **held**, with ids `o:pers-`, `o:fam-`, `o:inst-`, `o:obste-`; `share`; `basis`
(inheritance, purchase, dowry, gift, unknown); **member of**; **same** (two estates are one, with the reason); **event** (sale, division, the
secularisation of 1863, the expropriations of 1864, 1921 and 1945, 1949).

## Kinds of holder

| `kind` | Read from | A village is this colour |
|---|---|---|
| `church` | monastery, schit, metoh, church, bishopric, Metropolis | if its estates name only this kind; an `unclear` one beside it changes nothing |
| `boyar` | a rank or office, held or former (*biv*), a wife's title (*clucereasa*), *boieri*; an officer (*polcovnic*); princes and their families as private holders (rule `princely`) | the same |
| `free` | *moșneni*, *megiași*, "trei moși" | the same |
| `state` | *Stăpânirea*, the principality | the same |
| `mixed` | two or more of the above in one row | also when a village lies on estates of different kinds |
| `unclear` | none of the above; also schools, hospitals, trusts, towns (rule `institution`) | also when the holder is missing |

- **A name alone is no evidence**: a known boyar surname without a rank is `unclear`. A priest is not `church`, and a monastery named after a prince is not `state`.
- `partly: true`: some holders of the row have no word that tells their kind.
- The colour is our reading; if that is `unclear`, the kind the census prints; the card says which. If the two disagree, it shows both.

## Rules

1. `asPrinted` keeps the source's words. Who that is, is a separate claim that can be wrong and be corrected.
2. Two people of one name are not merged without a source that says so.
3. "held" in 1831 says who the census names as holder. It does not say how, since when, or where the boundary was.
4. No area or boundary is drawn unless a source has one.

## Published files

| File | Content |
|---|---|
| `index.json` | `format`, `scope` (`sample` or `all`, shown on the page), the Hotar data it was built with, the files |
| `catagrafie/1831.json` | `sources`, `entities` (estates), `claims` |
| `places/*.json` | only the places and units used: id, name, and the coordinates **copied from Hotar**, one file for each of Hotar's sources, because their licences differ. A place without `coord` is listed under its plasă as "without a point" |
| `base/`, `ohm/` | rivers and today's borders, copied from Hotar as they are |

The builder reads `data/1831/` and writes `site/data/`. Only with `--local` does it read `store/` and write `store/site-data/`; there is no way
to make it write the whole table to `site/`, and a test checks that every published row is in the sample.

## The table of 1831

One row for each row of the printed table.

| Column | Meaning |
|---|---|
| `id` | `c1831:<plasă>-<number>`; never changes |
| `district`, `no` | Hotar's id of the plasă or plai; the row in it |
| `villages`, `places`, `place_match` | names as printed, Hotar's ids, and how Hotar found them; separated by `; ` |
| `estate` | name of the estate, if printed |
| `estate_kind` | `boierească`, `mănăstirească`, `megieșească`; empty in most rows, so empty does not mean boyar land |
| `tenure` | `de-a valma` (held undivided), or empty |
| `owner_as_printed` | the holders in the words of the source |
| `families`, `labourers` | *familii*, *feciori de muncă*; empty: not in the book. Olt has no labourers at all |
| `scan` | number of the page image at archive.org |
| `check` | what a person should still compare with the page: `owner`, `estate`, or what is missing in the book |
