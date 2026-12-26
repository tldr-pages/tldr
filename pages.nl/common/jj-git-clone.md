# jj git clone

> Maak een nieuwe repo aan die gebaseerd is op een kloon van een Git-repo.
> Opmerking: Tenzij `--colocate` wordt gebruikt, is het geen geldige Git-repository en kunnen `git`-commando's er niet op worden gebruikt.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-git-clone>.

- Maak een nieuwe repo aan die gebaseerd is op een kloon van een Git-repo (de standaardmap is de naam van de repository):

`jj git clone {{bron}}`

- Maak een nieuwe repo aan die gebaseerd is op een kloon van een Git-repo in een specifieke map:

`jj git clone {{bron}} {{pad/naar/map}}`

- Maak een kloon aan en gebruik de opgegeven naam voor de nieuw aangemaakte remote:

`jj git clone --remote {{remote_naam}} {{bron}}`

- Kloon een Git-repo en haal alleen de 10 meest recente commits op:

`jj git clone --depth 10 {{bron}}`

- Kloon met colocatie van de Jujutsu-repo met de Git-repo (zodat zowel `jj`- als `git`-commando's in dezelfde map gebruikt kunnen worden):

`jj git clone --colocate {{bron}}`
