# git paste

> Verstuur commits naar een pastebin-site met `pastebinit`.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-paste>.

- Verstuur de patches tussen de huidige branch en zijn upstream naar een pastebin met `pastebinit`:

`git paste`

- Geef opties door aan `git format-patch` om een andere set commits te selecteren (`@^` selecteert de ouder van `HEAD`, dus de momenteel uitgecheckte commit wordt verstuurd):

`git paste {{@^}}`
