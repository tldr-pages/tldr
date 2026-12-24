# hg remove

> Verwijder opgegeven bestanden uit het staging-gebied.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/remove>.

- Verwijder bestanden of mappen uit het staging-gebied:

`hg remove {{pad/naar/bestand}}`

- Verwijder alle gestagede bestanden die overeenkomen met een opgegeven patroon:

`hg remove {{[-I|--include]}} {{patroon}}`

- Verwijder alle gestagede bestanden, behalve die welke overeenkomen met een opgegeven patroon:

`hg remove {{[-X|--exclude]}} {{patroon}}`

- Verwijder sub-repositories recursief:

`hg remove {{[-S|--subrepos]}}`

- Verwijder bestanden uit de repository die fysiek zijn verwijderd:

`hg remove {{[-A|--after]}}`
