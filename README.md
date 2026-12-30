# Ocina

Whose land was this village on, and when?

Ocina shows the estates of the historical Romanian lands on a map: who held them on a chosen date (boyars, monasteries, free
peasants, the state), how they passed on, and when they were divided or expropriated. *Ocină* is the old Romanian word for inherited land.

It is a companion of [Hotar](https://github.com/costinfl/hotar), which knows the villages and their administrative units, and of
[Meridian](https://github.com/costinfl/meridian), which knows the families. Static files, no server.

**This is historical research, not proof of ownership.** It ends in 1949 and has nothing about living people or restitution.

- [PLAN.md](PLAN.md): scope, phases, open questions
- [docs/data-format.md](docs/data-format.md): estates, holders, claims
- [docs/hotar.md](docs/hotar.md): what Ocina takes from Hotar
- [docs/sources-1831.md](docs/sources-1831.md): the first source, the census of Wallachia of 1831
- [NOTICE.md](NOTICE.md): licences, and what must not be published

Status: **https://www.costinfl.dev/ocina/status.html**. The site shows the census of 1831, 3,552 rows: **https://www.costinfl.dev/ocina/**. Each merge into `main` updates it.
A link can open a village (`#place=`) or a monastery (`#holder=o:inst-tismana`).

    python tools/check.py data/1831/holdings.csv          # is a table of the census sound?
    python builders/build.py                              # the table → site/data/ (needs a clone of Hotar beside this one, or --hotar)
    python -m unittest discover tests && node --test tests/*.test.mjs
    python -m http.server --bind 127.0.0.1                # then open http://localhost:8000/site/
