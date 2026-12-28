# pip lock

> Leg Python-pakketten en hun afhankelijkheden vast in een reproduceerbaar bestand.
> Experimentele functie van `pip`.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_lock/>.

- Genereer een `pylock.toml` voor het huidige project:

`pip lock {{[-e|--editable]}} .`

- Leg afhankelijkheden vast vanuit een requirements-bestand:

`pip lock {{[-r|--requirement]}} {{pad/naar/requirements.txt}}`

- Geef een eigen uitvoerbestand op voor de lock:

`pip lock {{[-o|--output]}} {{pad/naar/lockfile.toml}}`

- Leg een specifiek pakket en de afhankelijkheden ervan vast:

`pip lock {{pakket}}`
