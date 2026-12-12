# poetry-python

> Beheer Python-versies via Poetry.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#python>.

- Installeer de opgegeven Python-versie:

`poetry python install {{3.13.1}}`

- Toon alle Python-versies die door het systeem of Poetry worden beheerd:

`poetry python list`

- Toon alle Python-versies die door Poetry worden beheerd:

`poetry python list --managed`

- Verwijder de opgegeven Python-versie (indien beheerd door Poetry):

`poetry python remove {{3.13.1}}`
