# poetry cache

> Beheer de cache van Poetry.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#cache>.

- Toon de beschikbare caches van Poetry:

`poetry cache list`

- Verwijder alle pakketten uit een cache (bijv. PyPI):

`poetry cache clear PyPI --all`

- Verwijder een specifiek pakket uit een cache (Opmerking: moet het formaat `cache:pakket:versie` hebben):

`poetry cache clear {{pypi}}:{{requests}}:{{2.24.0}}`
