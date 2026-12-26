# jj operation log

> Toon het operatielog in een `jj`-repository.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-operation-log>.

- Toon het operatielog:

`jj {{[op|operation]}} log`

- Beperk het aantal te tonen operaties:

`jj {{[op|operation]}} log {{[-n|--limit]}} {{aantal}}`

- Toon operaties in omgekeerde volgorde (oudste eerst):

`jj {{[op|operation]}} log --reversed`

- Toon operaties zonder graaf:

`jj {{[op|operation]}} log {{[-G|--no-graph]}}`

- Toon het operatielog met een aangepaste sjabloon:

`jj {{[op|operation]}} log {{[-T|--template]}} "{{sjabloon}}"`
