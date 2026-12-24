# xml edit

> Bewerk een XML-document.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139594320>.

- Verwijder elementen die overeenkomen met een XPATH uit een XML-document:

`xml {{[ed|edit]}} {{[-d|--delete]}} "{{XPATH1}}" {{pad/naar/invoer.xml|uri}}`

- Verplaats een elementknooppunt van een XML-document van XPATH1 naar XPATH2:

`xml {{[ed|edit]}} {{[-m|--move]}} "XPATH1" "XPATH2" {{pad/naar/invoer.xml|uri}}`

- Hernoem alle attributen met de naam "id" naar "ID":

`xml {{[ed|edit]}} {{[-r|--rename]}} "//*/@id" -v "ID" {{pad/naar/invoer.xml|uri}}`

- Hernoem subelementen van het element "table" met de naam "rec" naar "record":

`xml {{[ed|edit]}} {{[-r|--rename]}} "/xml/table/rec" -v "record" {{pad/naar/invoer.xml|uri}}`

- Werk het XML-tabelrecord met "id=3" bij naar de waarde "id=5":

`xml {{[ed|edit]}} {{[-u|--update]}} "xml/table/rec[@id=3]/@id" {{[-v|--value]}} 5 {{pad/naar/invoer.xml|uri}}`

- Toon help:

`xml {{[ed|edit]}} {{[-h|--help]}}`
