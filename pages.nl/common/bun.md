# bun

> JavaScript-runtime en toolkit.
> Bevat een bundler, een testrunner en een pakketbeheerder.
> Meer informatie: <https://bun.com/docs>.

- Maak een nieuw Bun-project aan in de huidige map:

`bun init`

- Voer een JavaScript-bestand of een `package.json`-script uit:

`bun run {{pad/naar/bestand|scriptnaam}}`

- Voer unittests uit:

`bun test`

- Download en installeer alle pakketten die in `package.json` als afhankelijkheid staan:

`bun {{[i|install]}}`

- Voeg een afhankelijkheid toe aan `package.json`:

`bun {{[a|add]}} {{modulenaam}}`

- Verwijder een afhankelijkheid uit `package.json`:

`bun {{[rm|remove]}} {{modulenaam}}`

- Start een REPL (interactieve shell):

`bun repl`

- Upgrade Bun naar de nieuwste versie:

`bun upgrade`
