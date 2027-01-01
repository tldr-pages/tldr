# git replace

> Maak, toon en verwijder refs om objecten te vervangen.
> Meer informatie: <https://git-scm.com/docs/git-replace>.

- Vervang een commit door een andere en laat andere commits ongewijzigd:

`git replace {{object}} {{vervanging}}`

- Verwijder bestaande replace-refs voor de opgegeven objecten:

`git replace {{[-d|--delete]}} {{object}}`

- Bewerk de inhoud van een object interactief:

`git replace --edit {{object}}`
