# hg

> Mercurial - een gedistribueerd versiebeheersysteem.
> Sommige subcommando's, zoals `commit`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://www.mercurial-scm.org/help/commands>.

- Maak een lege Mercurial-repository aan:

`hg init`

- Kloon een externe Mercurial-repository van het internet:

`hg clone {{https://example.com/repo}}`

- Bekijk de status van een lokale repository:

`hg status`

- Voeg alle nieuwe bestanden toe aan de volgende commit:

`hg add`

- Commit wijzigingen naar de versiegeschiedenis:

`hg commit {{[-m|--message]}} {{berichttekst}}`

- Push lokale wijzigingen naar een externe repository:

`hg push`

- Haal alle wijzigingen op die op een remote zijn gemaakt:

`hg pull`

- Zet alles terug naar de staat van de laatste commit:

`hg update {{[-C|--clean]}}; hg purge`
