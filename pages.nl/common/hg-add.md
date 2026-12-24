# hg add

> Voeg opgegeven bestanden toe aan het staging-gebied voor de volgende commit in Mercurial.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/add>.

- Voeg bestanden of mappen toe aan het staging-gebied:

`hg add {{pad/naar/bestand}}`

- Voeg alle niet-gestagede bestanden toe die overeenkomen met een opgegeven patroon:

`hg add {{[-I|--include]}} {{patroon}}`

- Voeg alle niet-gestagede bestanden toe, behalve die welke overeenkomen met een opgegeven patroon:

`hg add {{[-X|--exclude]}} {{patroon}}`

- Voeg sub-repositories recursief toe:

`hg add {{[-S|--subrepos]}}`

- Simuleer het toevoegen van bestanden zonder iets uit te voeren:

`hg add {{[-n|--dry-run]}}`
