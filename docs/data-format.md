# Data format (proposal)

Not built yet. It follows Hotar: things, and dated **claims** about them, each with a source. Sources that disagree are all kept; a gap stays a gap.

| Thing | Example | Notes |
|---|---|---|
| estate (*moșie*) | `o:mosie-bezdeadu-dambovita` | it has a name of its own, may cover several villages, and one village may lie on several |
| person | `o:pers-…` | only when a source tells one from another of the same name |
| family | `o:fam-…` | Caragea, Văcărescu, Filipescu |
| institution | `o:inst-manastirea-tismana` | monasteries, the Metropolis, hospitals, the state |
| community | `o:obste-…` | free peasants (*moșneni*, *megieși*) who hold together |

Claims:

- **lies in**: estate → Hotar place, with a date and source.
- **held by**: estate or village → holder; `share` if the source gives one; `basis`: inheritance, purchase, dowry, gift, or unknown.
- **member of**: person → family.
- **event**: sale, donation, division; the secularisation of 1863; the expropriations of 1864, 1921 and 1945; 1949.

Rules:

1. `as_printed` keeps the source's words. Who that is, is a separate claim that can be wrong and be corrected.
2. Two people of one name are not merged without a source that says so.
3. "held by" in 1831 says who the census names as holder. It does not say how, since when, or where the boundary was.
4. No area or boundary is drawn unless a source has one.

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
