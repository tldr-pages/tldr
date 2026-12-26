# conda install

> Installeer pakketten in een bestaande conda-omgeving.
> Meer informatie: <https://docs.conda.io/projects/conda/en/latest/commands/install.html>.

- Installeer een of meer pakketten in de momenteel actieve conda-omgeving:

`conda install {{pakket1 pakket2 ...}}`

- Installeer één pakket in de momenteel actieve conda-omgeving via het kanaal conda-forge:

`conda install {{[-c|--channel]}} conda-forge {{pakket}}`

- Installeer één pakket in de momenteel actieve conda-omgeving via het kanaal conda-forge en negeer andere kanalen:

`conda install {{[-c|--channel]}} conda-forge --override-channels {{pakket}}`

- Installeer een specifieke versie van een pakket:

`conda install {{pakket}}={{versie}}`

- Installeer een pakket in een specifieke omgeving:

`conda install {{[-n|--name]}} {{omgeving}} {{pakket}}`

- Werk een pakket bij in de huidige omgeving:

`conda install --upgrade {{pakket}}`

- Installeer een pakket en ga akkoord met de transacties zonder te vragen:

`conda install {{[-y|--yes]}} {{pakket}}`
