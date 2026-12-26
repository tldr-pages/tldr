# jj absorb

> Splits wijzigingen in de bronrevisie en verplaats elke wijziging naar de dichtstbijzijnde aanpasbare voorouder waar de bijbehorende regels het laatst zijn gewijzigd.
> Wijzigingen met nul of meerdere overeenkomende gebieden in voorouderlijke revisies worden niet verplaatst.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-absorb>.

- Verplaats automatisch alle in aanmerking komende en ondubbelzinnige wijzigingen van een revisie naar andere revisies:

`jj absorb {{[-f|--from]}} {{revset}} {{[-t|--into]}} {{revsets}}`

- Verplaats alleen de wijzigingen in de opgegeven bestanden van een revisie naar andere revisies:

`jj absorb {{[-f|--from]}} {{revset}} {{[-t|--into]}} {{revsets}} {{filesets}}`
