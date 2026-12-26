# poetry check

> Beheer de validatie en consistentie van Poetry-bestanden.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#check>.

- Controleer de validatie en consistentie tussen `pyproject.toml` en `poetry.lock` voor Poetry:

`poetry check`

- Controleer of `poetry.lock` bestaat:

`poetry check --lock`

- Laat het mislukken als er waarschuwingen worden gemeld:

`poetry check --strict`
