# xml escape

> Escape speciale XML-tekens, bijv. `<a1>` → `&lt;a1&gt;`.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139540960>.

- Escape speciale XML-tekens in een tekenreeks:

`xml {{[esc|escape]}} "{{<a1>}}"`

- Escape speciale XML-tekens vanuit `stdin`:

`echo "{{<a1>}}" | xml {{[esc|escape]}}`

- Toon help:

`xml {{[esc|escape]}} --help`
