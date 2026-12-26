# xml unescape

> Maak escaping van speciale XML-tekens ongedaan, bijv. `&lt;a1&gt;` → `<a1>`.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139540960>.

- Maak escaping van speciale XML-tekens in een tekenreeks ongedaan:

`xml {{[unesc|unescape]}} "{{&lt;a1&gt;}}"`

- Maak escaping van speciale XML-tekens vanuit `stdin` ongedaan:

`echo "{{&lt;a1&gt;}}" | xml {{[unesc|unescape]}}`

- Toon help:

`xml {{[unesc|unescape]}} --help`
