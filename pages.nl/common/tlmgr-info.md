# tlmgr info

> Toon informatie over TeX Live-pakketten.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#info>.

- Toon alle beschikbare TeX Live-pakketten, waarbij geïnstalleerde pakketten worden voorafgegaan door `i`:

`tlmgr info`

- Toon alle beschikbare collecties:

`tlmgr info collections`

- Toon alle beschikbare schema's:

`tlmgr info scheme`

- Toon informatie over een specifiek pakket:

`tlmgr info {{pakket}}`

- Toon alle bestanden in een specifiek pakket:

`tlmgr info {{pakket}} --list`

- Toon alle geïnstalleerde pakketten:

`tlmgr info --only-installed`

- Toon alleen specifieke informatie over een pakket:

`tlmgr info {{pakket}} --data "{{name}},{{category}},{{installed}},{{size}},{{depends}},{{...}}"`

- Toon alle beschikbare pakketten als JSON-gecodeerde array:

`tlmgr info --json`
