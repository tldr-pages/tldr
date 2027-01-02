# gita

> Beheer meerdere Git-repositories naast elkaar.
> Zie ook: `git`.
> Meer informatie: <https://github.com/nosarthur/gita>.

- Toon een overzicht van a[ll] geregistreerde repositories:

`gita ll`

- Toon de [st]atus van alle geregistreerde repositories:

`gita st`

- Registreer een of meer repositories bij gita:

`gita add {{pad/naar/repo1 pad/naar/repo2 ...}}`

- Haal updates op voor alle geregistreerde repositories:

`gita pull`

- Voer een Git-commando uit op een specifieke repository:

`gita super {{repo_naam}} {{git_commando}}`

- Maak een groep repositories aan en stel deze in als actieve context:

`gita group add {{[-n|--name]}} {{groepsnaam}} {{repo1 repo2 ...}} && gita context {{groepsnaam}}`

- Haal updates op voor een of meer repositories of groepen:

`gita fetch {{repo1 repo2 ...|groep1 groep2 ...}}`

- Toon informatie over alle repositories:

`gita freeze`
