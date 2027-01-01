# git rerere

> Hergebruik oplossingen voor mergeconflicten.
> Meer informatie: <https://git-scm.com/docs/git-rerere>.

- Schakel rerere globaal in:

`git config --global rerere.enabled true`

- Vergeet de opgeslagen oplossing van een bestand:

`git rerere forget {{pad/naar/bestand}}`

- Controleer de status van opgeslagen oplossingen:

`git rerere status`
