# hub

> Een wrapper voor Git die commando's toevoegt voor het werken met op GitHub gebaseerde projecten.
> Als het is ingesteld volgens `hub alias`, kan `git` worden gebruikt om `hub`-commando's uit te voeren.
> Meer informatie: <https://hub.github.com/hub.1.html>.

- Kloon een repository met behulp van de slug (eigenaren kunnen de gebruikersnaam weglaten):

`hub clone {{gebruikersnaam}}/{{repo_naam}}`

- Maak een fork van de huidige repository (gekloond van een andere gebruiker) onder je GitHub-profiel:

`hub fork`

- Push de huidige lokale branch naar GitHub en maak er een PR voor aan in de oorspronkelijke repository:

`hub push {{remote_naam}} && hub pull-request`

- Maak een PR van de huidige (al gepushte) branch, waarbij het bericht van de eerste commit wordt hergebruikt:

`hub pull-request --no-edit`

- Maak een nieuwe branch met de inhoud van een pull request en schakel eroverheen:

`hub pr checkout {{pr_nummer}}`

- Upload de huidige (alleen lokale) repository naar je GitHub-account:

`hub create`

- Haal Git-objecten op van upstream en werk lokale branches bij:

`hub sync`
