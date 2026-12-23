# prowler

> Voer beoordelingen van best practices voor beveiliging, audits en compliancecontroles uit voor AWS, Azure, Google Cloud en Kubernetes.
> Sommige subopdrachten zoals `azure`, `gcp`, `kubernetes`, enz. hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://docs.prowler.com/user-guide/cli/tutorials/misc>.

- Voer een audit uit voor AWS, Azure, GCP of Kubernetes (als provider) met de standaardcontroles:

`prowler {{provider}}`

- Toon alle beschikbare controles voor een specifieke provider:

`prowler {{provider}} {{[-l|--list-checks]}}`

- Toon alle beschikbare services voor een specifieke provider:

`prowler {{provider}} --list-services`

- Genereer uitvoer in meerdere formaten, waaronder JSON-ASFF voor AWS Security Hub:

`prowler {{provider}} --output-modes {{csv,json-asff,html,...}}`

- Voer uit in uitgebreide modus:

`prowler {{provider}} --verbose`

- Filter bevindingen op status:

`prowler {{provider}} --status {{PASS,FAIL,MANUAL}}`

- Toon de help:

`prowler --help`

- Toon de versie:

`prowler {{[-v|--version]}}`
