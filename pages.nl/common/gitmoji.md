# gitmoji

> Voeg interactief emoji's toe aan commits.
> Meer informatie: <https://github.com/carloscuesta/gitmoji-cli>.

- Start de commitwizard:

`gitmoji --commit`

- Initialiseer de Git-hook (zodat `gitmoji` wordt uitgevoerd telkens wanneer `git commit` wordt uitgevoerd):

`gitmoji --init`

- Verwijder de Git-hook:

`gitmoji --remove`

- Toon alle beschikbare emoji's en hun beschrijvingen:

`gitmoji --list`

- Zoek in de emojilijst naar een lijst van trefwoorden:

`gitmoji --search {{trefwoord1}} {{trefwoord2}}`

- Werk de gecachete lijst van emoji's bij vanuit de hoofdrepository:

`gitmoji --update`

- Configureer globale voorkeuren:

`gitmoji --config`
