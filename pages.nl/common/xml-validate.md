# xml validate

> Valideer XML-documenten.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139576400>.

- Valideer een of meer XML-documenten alleen op well-formedness:

`xml {{[val|validate]}} {{pad/naar/invoer1.xml|uri1 pad/naar/invoer2.xml|uri2 ...}}`

- Valideer een of meer XML-documenten tegen een Document Type Definition (DTD):

`xml {{[val|validate]}} {{[-d|--dtd]}} {{pad/naar/schema.dtd}} {{pad/naar/invoer1.xml|uri1 pad/naar/invoer2.xml|uri2 ...}}`

- Valideer een of meer XML-documenten tegen een XML Schema Definition (XSD):

`xml {{[val|validate]}} {{[-s|--xsd]}} {{pad/naar/schema.xsd}} {{pad/naar/invoer1.xml|uri1 pad/naar/invoer2.xml|uri2 ...}}`

- Valideer een of meer XML-documenten tegen een Relax NG-schema (RNG):

`xml {{[val|validate]}} {{[-r|--relaxng]}} {{pad/naar/schema.rng}} {{pad/naar/invoer1.xml|uri1 pad/naar/invoer2.xml|uri2 ...}}`

- Toon help:

`xml {{[val|validate]}} --help`
