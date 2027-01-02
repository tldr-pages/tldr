# git gui

> Een GUI voor Git om branches, commits en remotes te beheren en lokale samenvoegingen uit te voeren.
> Zie ook: `git cola`, `gitk`.
> Meer informatie: <https://git-scm.com/docs/git-gui>.

- Start de GUI:

`git gui`

- Toon een specifiek bestand met de auteursnaam en commit-hash bij elke regel:

`git gui blame {{pad/naar/bestand}}`

- Open `git gui blame` bij een specifieke revisie:

`git gui blame {{revisie}} {{pad/naar/bestand}}`

- Open `git gui blame` en scrol de weergave naar een specifieke regel:

`git gui blame --line={{regel}} {{pad/naar/bestand}}`

- Open een venster om één commit te maken en keer naar de shell terug wanneer die klaar is:

`git gui citool`

- Open `git gui citool` in de modus "Laatste commit wijzigen":

`git gui citool --amend`

- Open `git gui citool` in een alleen-lezenmodus:

`git gui citool --nocommit`

- Toon een browser voor de tree van een specifieke branch en open de blame-tool bij het klikken op bestanden:

`git gui browser maint`
