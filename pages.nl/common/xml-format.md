# xml format

> Formatteer een XML-document.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139569312>.

- Formatteer een XML-document, waarbij met tabs wordt ingesprongen:

`xml {{[fo|format]}} {{[-t|--indent-tab]}} {{pad/naar/invoer.xml|uri}} >{{pad/naar/uitvoer.xml}}`

- Formatteer een HTML-document, waarbij met 4 spaties wordt ingesprongen:

`xml {{[fo|format]}} {{[-H|--html]}} {{[-s|--indent-spaces]}} 4 {{pad/naar/invoer.html|uri}} >{{pad/naar/uitvoer.html}}`

- Herstel de leesbare delen van een misvormd XML-document, zonder inspringing:

`xml {{[fo|format]}} {{[-R|--recover]}} {{[-n|--noindent]}} {{pad/naar/misvormd.xml|uri}} >{{pad/naar/hersteld.xml}}`

- Formatteer een XML-document vanuit `stdin` en verwijder de `DOCTYPE`-declaratie:

`cat {{pad/naar/invoer.xml}} | xml {{[fo|format]}} {{[-D|--dropdtd]}} >{{pad/naar/uitvoer.xml}}`

- Formatteer een XML-document zonder de XML-declaratie:

`xml {{[fo|format]}} {{[-o|--omit-decl]}} {{pad/naar/invoer.xml|uri}} >{{pad/naar/uitvoer.xml}}`

- Toon help:

`xml {{[fo|format]}} --help`
