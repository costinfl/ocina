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
  that the land was held undivided. The holders in it are in **holders**.
- **counted**: families and labourers of the whole row, all its villages together. They are never divided among the villages.
- **kind**: what kind of holder. There are up to two, and they can disagree:
  - `src: ["catagrafie1831"]`: the kind the census prints, where it does (`boierească` → `boyar`, `mănăstirească` → `church`, `megieșească` → `free`), with its
    word in `asPrinted`;
  - `src: ["ocina-rules"]`: our reading of the holder's words, with the `words` it rests on and, for each of them, its `rule` in
    `builders/tables/kinds.csv`, where the limits of each rule are written.
  - `of`: the kinds of a `mixed` one.
- **holders** (`src: ["ocina-rules"]`): the cell of **held** split into holders by `builders/holders.py`, see below. `before`: who had sold it by then, in the words of the census; not a holder.
- `check` stands on the claim or name it is about: `owner` on **held** and on our **kind** and **holders**, `estate` on the name. It is copied from the table and only
  leaves when it leaves the table.

Later, without changing the above: ids of the other holders, `o:pers-`, `o:fam-`, `o:obste-`; `share`; `basis`
(inheritance, purchase, dowry, gift, unknown); **member of**; **same** (two estates are one, with the reason); **event** (sale, division, the
secularisation of 1863, the expropriations of 1864, 1921 and 1945, 1949).

### Holders over time

`owners/holdings.json`, from `data/owners/holdings.csv`: claims **held** by other sources than the census, or by the census where it tells of a sale (Lamba), for one estate, in the order of the source. This can begin before 1775, if the source does.

    { "claim": "held", "estate": "o:1831-plasa-jilava-ialomita-1", "asPrinted": "Vornicul Moruzi", "how": "marriage", "note": "…", "from": "1780", "to": "1797", "unsure": ["from", "to"], "src": ["soare1942"], "page": 24 }

- `from`, `to`: years. `unsure` names those that have a question mark in the source; `null` and unsure: the source does not know; `null` alone: it gives no end.
- `between`: true if the source only says that it was at some time between the two years. The same year twice: the source is of that year, and does not say since when.
- `unsure: ["estate"]`: it is not sure that the source means this estate, as where it names an owner for a commune of two villages.
- `how`: `marriage`, `inheritance`, `purchase`, `agreement`: how it came to this holder, only if the source says so. `part`: a lot of the estate, as printed.
- `holder`: the same person in `holders/people.json`, or the same house in `holders/churches.json`, with `unsure: ["holder"]` if doubtful. `note`: our words. Living people are not named, so heirs stay "the heirs of".
- Owners whom the source names together have one claim, unless one of them is joined; then each has his own, and `note` says how they are printed.
- It is not the census, and does not change it. Where it gives another holder for 1831, the page says so.

## Holders

    { "claim": "holders", "estate": "o:1831-…", "holders": [
        { "text": "biv vel sărdar Ștefan Miculescu", "type": "person", "office": [{ "name": "serdar", "grade": "vel", "former": true }], "name": "Ștefan Miculescu", "kind": "boyar" },
        { "text": "Radu sin popa Ion", "type": "person", "kin": [{ "as": "son", "of": "popa Ion" }], "name": "Radu", "kind": "free", "member": true, "with": ["frații lui"] },
        { "text": "moșneni pe trei moși și jumătate", "type": "free", "shares": 3.5, "kind": "free" }], "rest": ["alt trup"], "src": ["ocina-rules"], ... }

Each one is a **mention** in one row. Only churches are joined, by `holder`; two people of one name are not said to be one person.

| Field | Meaning |
|---|---|
| `text` | the piece of the cell, letter for letter, or without the marks at its ends |
| `type` | `person`, `house` (*casa*: a family's or a dead person's), `family` (*boierii Plopeni*, *Dolățeștii*), `church`, `free` (*moșneni*, *trei moși*), `state`, `institution`, `others` (*lăcuitorii*) |
| `name`, `from` | as printed, without office; *ot Craiova*. Spelling and case are not changed: *Radului Vodă* stays |
| `office` | one or more: `name` from `builders/tables/offices.csv`, `grade` (*vel*, *vtori*, *treti*), `former` (*biv*), `wife` (*clucereasa*: her husband's office, or her late husband's) |
| `title`, `late` | *popa*, *cocoana*, *dohtorul*; *răposat* |
| `kin` | `as` (son, brother, wife …), and `of` in the source's words, or `to: "previous"`: the holder named before (*brat ego*). `as: "of"`: *a*, *al*, *lui*; the text does not say what |
| `kind` | the kind, as in the claim **kind**, from the words about this holder; none if there are none. `member`: he is called *moșnean* by the words around his name |
| `under` | the church it belongs to, in the source's words: *schitul Seaca, metohul m-rii Cozia* |
| `shares` | number of *moși*, where it is read |
| `land` | the part of the estate he is named for, if the cell names parts; also *Braneții a vornicului …*, where the row has an estate or a village of this name |
| `with` | people held with, not named: *cu cetașii lor*. `said`: other words about him |
| `family` | the surname, if one in the plural stands for several: *Costache și Alecu Plopeștii* |
| `unsure` | what a person should look at: `name`, `no name`, `office`, `surname` (*Ion și Radu Plopeanu*: is the first a Plopeanu too?), `type` (*m-rea Pasărea și Plumbuita*; a person or a piece of land?), `kinds`, `land`, `holder` (the join is doubtful) |
| `holder` | which monastery, church or bishopric: an id in `holders/churches.json` |

`rest`: words that the rules did not place. Nothing with a capital letter is dropped in silence; a test checks it on the whole table.

The rules had a doubt in 80 rows. Each was looked at, on the page too. Where the pattern was clear, the rules were corrected; the other rows are in `builders/tables/splits.csv`
(the columns are explained in `builders/splits.py`), with the cut made by hand where the rules cut wrongly, the doubt that stays (`open`) and the reason (`why`). So an `unsure` other than
`holder` now means that a person or Claude looked, and the source does not say. A test fails if the rules doubt a row that is not in this table.

### Monasteries and churches

`holders/churches.json` has one entity for each: `{ "id": "o:inst-tismana", "type": "church", "names": [{ "name": "mănăstirea Tismana", "lang": "ro" }], "note"?, "was"? }`. An id never
changes and is never reused; `was` has the ids of houses that turned out to be this one. The joins are written one by one in `builders/tables/churches.csv`, which says when two spellings are one house:

- The same name, apart from case and article (*Dealu, Dealul, Dealului*), spelling (*Tizmana*) or a clear misreading: joined.
- Doubtful, but likely: joined, with `unsure: ["holder"]` on the mention and the reason in `note`. So is a skete that has the name of a monastery in another county.
- Several can be meant (*Sf. Gheorghe*: Nou or Vechi?): not joined; the table has a row without an id that says why.
- The same name far apart (*Crasna* in Gorj and in Săcuieni): two houses. So are a bishopric and a monastery of one town.
- `under` is not a join: a dependency and its mother house stay two.

`name` is the usual name today, given by us; the book's spelling is in the mentions.

### People

`holders/people.json` has one entity for each person who is joined: `{ "id": "o:pers-grigore-ghica-domn", "type": "person", "names", "note" }`; `note` is the reason. The joins are in
`builders/tables/people.csv`: a given name, a surname and an office together, never a name alone. The owner approves each.

- The father can take the place of the office (`Hristodor:son of serdar Iamandi Filitis` in the table), where he is what tells who it is; so can the husband (`Zmaranda:wife of Costandin Periețeanu`).
- A woman named by her husband's office is a person of her own (`wife of clucer` in the table), not joined to him.
- One name with two offices is two people, until the owner says otherwise (Grigore Ghica, *domn* and *cneaz*; Alexandru Vilara, *hatman* and *vistier*; others only as doubtful, such as Alecu Ghica, *spătar* and *vornic*).
- The list of boyars of 1829 (Filitti, 1929) helps: one man in it, with this name and office, is a reason to join *Niță*, *Ioniță* and *Ioan Drugănescu*; two men are a reason not to (Costache Neculescu, *stolnic* and *sluger*).
  Where it is silent, a difference of spelling is joined only as doubtful.
- A surname and an office without a given name: only where the owner approves that row, and doubtful, unless a source has nobody else (*banul Brâncoveanu*). `?` after the office of a form (`Văcărescu:ban?`) puts `unsure: ["holder"]` on the mentions of this form alone.
- Doubtful, so joined with `unsure: ["holder"]` on every mention (`unsure` in the table): a lower office in counties that do not touch, a grade that differs,
  dead (*răposat*) in one row but not in another, the house (*casa*) in one row and the person in another.
- Not joined: a surname that differs by a letter (unless the owner approves it, as *Modreanu* for *Codreanu*); a name without an office, unless the owner approves that row (`Mihai Filipescu:?`), and then doubtful.
  `@arges` after a form: only in that county; `@parscovului-buzau`: only in that plasă.
- Two that turn out to be one keep one id; the other stands in `was`, and links to it still work.
- A join that turns out to be wrong is taken back; its id is not used again and leads nowhere (`o:pers-elenca-barcaneasca`: Elena of Sălciile was *Elenca Caragea* in 1831).
- Family trees without sources, such as on Geni.com, are no reason to join; a note can cite one as doubtful.
- One row can have a page too, if a source tells who it is; so people of one name are told apart (Alexandru Scarlat Ghica, *vornic*, and Alecu Ghica, *vornic* and *spătar*).
- A father and a son with the same name and office cannot be told apart by this rule.

### Relatives

`holders/people.json` also has claims `{ "claim": "kin", "person", "is", "of", "src", "url", "note", "unsure"? }`: `person` is the `brother`, `nephew` or `brotherInLaw` of `of`. They are
written in `builders/tables/kin.csv`, each with its page and reason. This is no genealogy: both are holders in the census, and nobody else is entered. That the holder is the person in the
source is our reading: it rests on the name with an office or a village, and `unsure` says when that is weak.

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
2. Two people of one name are not merged without a source that says so, or the owner's decision, with its reason.
3. "held" in 1831 says who the census names as holder. It does not say how, since when, or where the boundary was.
4. No area or boundary is drawn unless a source has one.

## Published files

| File | Content |
|---|---|
| `index.json` | `format`, the number of rows, the Hotar data it was built with, the files |
| `catagrafie/1831.json` | `sources`, `entities` (estates), `claims` |
| `holders/churches.json` | the monasteries, churches and bishoprics that the holders are joined to |
| `holders/people.json` | the people that the owner has joined |
| `owners/holdings.json` | who held an estate over time, by other sources |
| `places/*.json` | only the places and units used: id, name, and the coordinates **copied from Hotar**, one file for each of Hotar's sources, because their licences differ. A place without `coord` is listed under its plasă as "without a point" |
| `base/`, `ohm/` | rivers and today's borders, copied from Hotar as they are |

`builders/build.py` reads `data/1831/holdings.csv` and writes `site/data/`. Correct the table, never the files of the site; a test checks that they agree.

## The table of 1831

One row for each row of the printed table.

| Column | Meaning |
|---|---|
| `id` | `c1831:<plasă>-<number>`; never changes |
| `district`, `no` | Hotar's id of the plasă or plai; the row in it, a letter if it was added later (`7a`) |
| `villages`, `places`, `place_match` | names as printed, Hotar's ids, and how Hotar found them; separated by `; ` |
| `estate` | name of the estate, if printed |
| `estate_kind` | `boierească`, `mănăstirească`, `megieșească`; empty in most rows, so empty does not mean boyar land |
| `tenure` | `de-a valma` (held undivided), or empty |
| `owner_as_printed` | the holders in the words of the source |
| `families`, `labourers` | *familii*, *feciori de muncă*; empty: not in the book. Olt has no labourers at all |
| `scan` | number of the page image at archive.org |
| `check` | what a person should still compare with the page: `owner`, `estate`, or what is missing in the book |
