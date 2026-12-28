# pip config

> Beheer de lokale en globale configuratie van pip.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_config/>.

- Toon alle configuratiewaarden:

`pip config list`

- Toon configuratiebestanden en hun waarden:

`pip config debug`

- Stel de waarde van een commando-optie in:

`pip config set {{commando.optie}} {{waarde}} {{--global|--user|--site}}`

- Toon de waarde van een commando-optie:

`pip config get {{commando.optie}} {{--global|--user|--site}}`

- Verwijder de waarde van een commando-optie:

`pip config unset {{commando.optie}} {{--global|--user|--site}}`

- Bewerk het configuratiebestand met de standaardeditor:

`pip config edit {{--global|--user|--site}}`

- Bewerk het configuratiebestand met een specifieke editor:

`pip config edit {{--global|--user|--site}} --editor {{pad/naar/editor}}`
