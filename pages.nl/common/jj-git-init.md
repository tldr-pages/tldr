# jj git init

> Maak een nieuwe door Git ondersteunde Jujutsu-repo aan.
> Opmerking: Tenzij `--colocate` wordt gebruikt, is het geen geldige Git-repository en kunnen `git`-commando's er niet op worden gebruikt.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-git-init>.

- Maak een nieuwe door Git ondersteunde repo aan in de huidige map:

`jj git init`

- Maak een nieuwe door Git ondersteunde repo aan in de opgegeven map:

`jj git init {{pad/naar/map}}`

- Initialiseer de Jujutsu-repository als een geldige Git-repository (zodat zowel `jj`- als `git`-commando's in dezelfde map gebruikt kunnen worden):

`jj git init --colocate`

- Initialiseer de Jujutsu-repository op basis van een bestaande Git-repository:

`jj git init --git-repo {{git_repo}}`
