# xml transform

> Transformeer XML-documenten met behulp van XSLT.
> Meer informatie: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139602800>.

- Transformeer een XML-document met een XSL-stylesheet, waarbij één XPATH-parameter en één letterlijke tekenreeksparameter worden meegegeven:

`xml {{[tr|transform]}} {{pad/naar/stylesheet.xsl}} -p "{{Count='count(/xml/table/rec)'}}" -s {{Text="Count="}} {{pad/naar/invoer.xml|uri}}`

- Toon help:

`xml {{[tr|transform]}} --help`
