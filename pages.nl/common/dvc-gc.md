# dvc gc

> Verwijder ongebruikte bestanden en mappen uit de cache of externe opslag.
> Meer informatie: <https://doc.dvc.org/command-reference/gc>.

- Ruim de cache op en bewaar alleen versies waarnaar de huidige werkruimte verwijst:

`dvc gc {{[-w|--workspace]}}`

- Ruim de cache op en bewaar alleen versies waarnaar branches, tags en commits verwijzen:

`dvc gc {{[-a|--all-branches]}} {{[-T|--all-tags]}} {{[-A|--all-commits]}}`

- Ruim de cache op, inclusief de standaard externe cloudopslag (indien ingesteld):

`dvc gc {{[-A|--all-commits]}} {{[-c|--cloud]}}`

- Ruim de cache op, inclusief een specifieke externe cloudopslag:

`dvc gc {{[-A|--all-commits]}} {{[-c|--cloud]}} {{[-r|--remote]}} {{remote_naam}}`
