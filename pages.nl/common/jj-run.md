# jj run

> Voer een commando uit over een reeks revisies en pas elke revisie aan met de resulterende wijzigingen.
> Elke revisie wordt in een geïsoleerde werkkopie uitgecheckt voordat het commando wordt uitgevoerd.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-run>.

- Voer een commando uit op de huidige revisie:

`jj run -- {{commando}}`

- Voer een commando uit over een revset:

`jj run {{[-r|--revision]}} {{revset}} -- {{commando}}`

- Voer een formatter uit over alle commits in een stapel:

`jj run {{[-r|--revision]}} 'trunk()..@' -- cargo fmt`

- Toon de change-ID van elke revisie in een revset (`$JJ_CHANGE_ID` wordt door `jj run` voor elke revisie ingesteld):

`jj run {{[-r|--revision]}} {{revset}} -- sh -c 'echo $JJ_CHANGE_ID'`

- Voer een commando parallel uit over meerdere revisies:

`jj run {{[-r|--revision]}} {{revset}} {{[-j|--jobs]}} {{aantal_taken}} -- {{commando}}`

- Simuleer het uitvoeren van een commando zonder commits te herschrijven:

`jj run --ignore-changes {{[-r|--revision]}} {{revset}} -- {{commando}}`

- Voer een commando uit en houd de inhoud van de nakomelingen ongewijzigd:

`jj run --restore-descendants {{[-r|--revision]}} {{revset}} -- {{commando}}`

- Voer een commando uit vanuit de hoofdmap van de werkruimte in plaats van de hoofdmap van elke revisie:

`jj run {{[-r|--revision]}} {{revset}} --root -- {{commando}}`
