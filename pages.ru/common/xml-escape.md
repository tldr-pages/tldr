# xml escape

> Экранировать специальные символы XML, например `<a1>` → `&lt;a1&gt;`.
> Больше информации: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139540960>.

- Экранировать специальные символы XML в строке:

`xml {{[esc|escape]}} "{{<a1>}}"`

- Экранировать специальные символы XML из `stdin`:

`echo "{{<a1>}}" | xml {{[esc|escape]}}`

- Показать справку:

`xml {{[esc|escape]}} --help`
