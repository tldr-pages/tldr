# xml elements

> Extraheer elementen en toon de structuur van een XML-document.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139665568>.

- Extraheer elementen uit een XML-document (levert XPATH-expressies op):

`xml {{[el|elements]}} {{pad/naar/invoer.xml|uri}} >{{pad/naar/elementen.xpath}}`

- Extraheer elementen en hun attributen uit een XML-document:

`xml {{[el|elements]}} -a {{pad/naar/invoer.xml|uri}} >{{pad/naar/elementen.xpath}}`

- Extraheer elementen en hun attributen en waarden uit een XML-document:

`xml {{[el|elements]}} -v {{pad/naar/invoer.xml|uri}} >{{pad/naar/elementen.xpath}}`

- Print gesorteerde unieke elementen uit een XML-document om de structuur te zien:

`xml {{[el|elements]}} -u {{pad/naar/invoer.xml|uri}}`

- Print gesorteerde unieke elementen uit een XML-document tot een diepte van 3:

`xml {{[el|elements]}} -d3 {{pad/naar/invoer.xml|uri}}`

- Toon help:

`xml {{[el|elements]}} --help`
