# git authors

> Genereer een lijst van committers van een Git-repository.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-authors>.

- Toon een volledige lijst van committers op `stdout` in plaats van in het bestand `AUTHORS`:

`git authors {{[-l|--list]}}`

- Voeg de lijst van committers toe aan het bestand `AUTHORS` en open het in de standaardeditor:

`git authors`

- Voeg de lijst van committers, zonder e-mailadressen, toe aan het bestand `AUTHORS` en open het in de standaardeditor:

`git authors --no-email`
