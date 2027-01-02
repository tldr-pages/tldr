# git squash

> Squash meerdere commits tot één commit.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-squash>.

- Voeg alle commits van een specifieke branch als één commit samen met de huidige branch:

`git squash {{bronbranch}}`

- Squash alle commits vanaf een specifieke commit in de huidige branch:

`git squash {{commit}}`

- Squash de `n` laatste commits en commit met een bericht:

`git squash HEAD~{{n}} "{{bericht}}"`

- Squash de `n` laatste commits en commit met de samengevoegde individuele berichten:

`git squash --squash-msg HEAD~{{n}}`
