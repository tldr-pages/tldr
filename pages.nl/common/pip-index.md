# pip index

> Inspecteer informatie die beschikbaar is uit pakketindexen.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_index/>.

- Toon alle beschikbare versies van een pakket:

`pip index versions {{pakket}}`

- Toon versies van een specifieke index:

`pip index versions {{pakket}} --index-url {{https://test.pypi.org/simple/}}`

- Neem pre-releaseversies mee:

`pip index versions {{pakket}} --pre`

- Neem een extra index mee:

`pip index versions {{pakket}} --extra-index-url {{https://example.com/simple/}}`

- Toon versies voor een specifiek platform:

`pip index versions {{pakket}} --platform {{linux_x86_64}}`
