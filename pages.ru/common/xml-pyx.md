# xml pyx

> Конвертировать XML-документ в формат PYX (ESIS — ISO 8879).
> Больше информации: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139550832>.

- Конвертировать XML-документ в формат PYX:

`xml pyx {{путь/к/вводу.xml|uri}} >{{путь/к/выводу.pyx}}`

- Конвертировать XML-документ из `stdin` в формат PYX:

`cat {{путь/к/вводу.xml}} | xml pyx >{{путь/к/выводу.pyx}}`

- Показать справку:

`xml pyx --help`
