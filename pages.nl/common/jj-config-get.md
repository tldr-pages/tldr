# jj config get

> Haal de waarde van een opgegeven configuratieoptie op.
> In tegenstelling tot `jj config list` wordt het resultaat zonder extra opmaak afgedrukt, voor gebruik in scripts.
> Zie ook: `jj config list`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-config-get>.

- Haal de waarde van een configuratieoptie op:

`jj config {{[g|get]}} {{naam}}`

- Haal de ingestelde gebruikersnaam op:

`jj config {{[g|get]}} user.name`

- Haal het ingestelde e-mailadres van de gebruiker op:

`jj config {{[g|get]}} user.email`

- Haal de standaard revset voor het logcommando op:

`jj config {{[g|get]}} revsets.log`
