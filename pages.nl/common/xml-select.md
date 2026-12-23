# xml select

> Selecteer uit XML-documenten met behulp van XPATHs.
> Tip: gebruik `xml elements` om de XPATHs van een XML-document te tonen.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139652416>.

- Selecteer alle elementen die overeenkomen met "XPATH1" en print de waarde van hun subelement "XPATH2":

`xml {{[sel|select]}} {{[-t|--template]}} {{[-m|--match]}} "{{XPATH1}}" {{[-v|--value-of]}} "{{XPATH2}}" {{pad/naar/invoer.xml|uri}}`

- Zoek "XPATH1" en print de waarde van "XPATH2" als tekst met nieuwe regels:

`xml {{[sel|select]}} {{[-T|--text]}} {{[-t|--template]}} {{[-m|--match]}} "{{XPATH1}}" {{[-v|--value-of]}} "{{XPATH2}}" {{[-n|--nl]}} {{pad/naar/invoer.xml|uri}}`

- Tel de elementen van "XPATH1":

`xml {{[sel|select]}} {{[-t|--template]}} {{[-v|--value-of]}} "count({{XPATH1}})" {{pad/naar/invoer.xml|uri}}`

- Tel alle knooppunten in een of meer XML-documenten:

`xml {{[sel|select]}} {{[-T|--text]}} {{[-t|--template]}} {{[-f|--inp-name]}} {{[-o|--output]}} " " {{[-v|--value-of]}} "count(node())" {{[-n|--nl]}} {{pad/naar/invoer1.xml|uri}} {{pad/naar/invoer2.xml|uri}}`

- Toon help:

`xml {{[sel|select]}} --help`
