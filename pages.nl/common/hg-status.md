# hg status

> Toon bestanden die in de werkmap zijn gewijzigd.
> Meer informatie: <https://www.mercurial-scm.org/help/commands/status>.

- Toon de status van gewijzigde bestanden:

`hg status`

- Toon alleen gewijzigde bestanden:

`hg status {{[-m|--modified]}}`

- Toon alleen toegevoegde bestanden:

`hg status {{[-a|--added]}}`

- Toon alleen verwijderde bestanden:

`hg status {{[-r|--removed]}}`

- Toon alleen verwijderde (maar gevolgde) bestanden:

`hg status {{[-d|--deleted]}}`

- Toon wijzigingen in de werkmap ten opzichte van een opgegeven changeset:

`hg status --rev {{revisie}}`

- Toon alleen bestanden die overeenkomen met een opgegeven `glob`-patroon:

`hg status {{[-I|--include]}} {{patroon}}`

- Toon bestanden, behalve die welke overeenkomen met een opgegeven `glob`-patroon:

`hg status {{[-X|--exclude]}} {{patroon}}`
