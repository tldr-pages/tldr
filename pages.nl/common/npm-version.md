# npm version

> Verhoog de versie van een node-pakket.
> Meer informatie: <https://docs.npmjs.com/cli/npm-version/>.

- Toon de versie:

`npm version`

- Verhoog de minor-versie:

`npm version minor`

- Stel een specifieke versie in:

`npm version {{versie}}`

- Verhoog de patch-versie zonder een Git-tag aan te maken:

`npm version patch --no-git-tag-version`

- Verhoog de major-versie met een aangepast commitbericht:

`npm version major {{[-m|--message]}} "{{Upgrade naar %s om redenen}}"`
