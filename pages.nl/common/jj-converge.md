# jj converge

> Laat uiteenlopende wijzigingen samenkomen.
> Probeert divergentie op te lossen door twee of meer zichtbare revisies van een bepaalde wijziging te vervangen door één enkele revisie.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-converge>.

- Laat uiteenlopende revisies samenkomen in de standaard zoekruimte (ingesteld via `revsets.converge`):

`jj converge`

- Laat uiteenlopende revisies samenkomen binnen een specifieke zoekruimte:

`jj converge {{[-r|--revision]}} {{revset}}`

- Los divergentie op zonder interactieve prompts:

`jj converge --no-interactive`
