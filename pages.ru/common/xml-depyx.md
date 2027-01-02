# xml depyx

> Конвертировать документ PYX (ESIS — ISO 8879) в формат XML.
> Больше информации: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139550832>.

- Конвертировать документ PYX (ESIS — ISO 8879) в формат XML:

`xml {{[p2x|depyx]}} {{путь/к/вводу.pyx|uri}} >{{путь/к/выводу.xml}}`

- Конвертировать документ PYX из `stdin` в формат XML:

`cat {{путь/к/вводу.pyx}} | xml {{[p2x|depyx]}} >{{путь/к/выводу.xml}}`

- Показать справку:

`xml {{[p2x|depyx]}} --help`
