# npm deprecate

> Markeer een versie of een reeks versies van een `npm`-pakket als verouderd (deprecated).
> Meer informatie: <https://docs.npmjs.com/cli/npm-deprecate/>.

- Markeer een specifieke versie van een pakket als verouderd:

`npm deprecate {{pakketnaam}}@{{versie}} "{{deprecatiebericht}}"`

- Markeer een reeks versies van een pakket als verouderd:

`npm deprecate {{pakketnaam}}@"<{{versiebereik}}" "{{deprecatiebericht}}"`

- Hef de verouderd-markering van een specifieke versie van een pakket op:

`npm deprecate {{pakketnaam}}@{{versie}} ""`
