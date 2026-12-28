# pip wheel

> Bouw wheel-archieven voor pakketten en afhankelijkheden.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_wheel/>.

- Bouw een wheel voor een pakket:

`pip wheel {{pakket}}`

- Bouw wheels voor pakketten in een requirements-bestand:

`pip wheel {{[-r|--requirement]}} {{pad/naar/requirements.txt}}`

- Bouw een wheel naar een specifieke map:

`pip wheel {{pakket}} {{[-w|--wheel-dir]}} {{pad/naar/map}}`

- Bouw een wheel zonder afhankelijkheden:

`pip wheel {{pakket}} --no-deps`

- Bouw een wheel van een lokaal project:

`pip wheel {{pad/naar/project}}`

- Bouw een wheel van een Git-repository:

`pip wheel git+{{https://github.com/gebruiker/repo.git}}`
