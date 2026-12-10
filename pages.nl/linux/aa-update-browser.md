# aa-update-browser

> Werk AppArmor-browserprofielen bij zodat ze ondersteunde abstracties gebruiken.
> Onderdeel van de AppArmor-suite.
> Meer informatie: <https://manned.org/aa-update-browser>.

- Toon ([l]ist) beschikbare browserabstractieprofielen:

`sudo aa-update-browser -l`

- Toon welke wijzigingen in een profiel zouden worden aangebracht zonder ze toe te passen ([d]ry-run):

`sudo aa-update-browser -d {{pad/naar/profiel}}`

- Werk ([u]pdate) een profiel bij met specifieke abstracties:

`sudo aa-update-browser -u {{abstractie1,abstractie2,...}} {{pad/naar/profiel}}`

- Verwijder alle abstracties uit een profiel:

`sudo aa-update-browser -u '' {{pad/naar/profiel}}`

- Toon help:

`aa-update-browser -h`
