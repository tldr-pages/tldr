# git obliterate

> Verwijder bestanden en wis hun geschiedenis uit een Git-repository.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-obliterate>.

- Wis het bestaan van specifieke bestanden:

`git obliterate {{bestand_1 bestand_2 ...}}`

- Wis het bestaan van specifieke bestanden tussen 2 commits:

`git obliterate {{bestand_1 bestand_2 ...}} -- {{commit_hash_1}}..{{commit_hash_2}}`
