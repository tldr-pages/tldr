# git sed

> Vervang patronen in door Git beheerde bestanden met sed.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-sed>.

- Vervang de opgegeven tekst in de huidige repository:

`git sed '{{zoektekst}}' '{{vervangtekst}}'`

- Vervang de opgegeven tekst en commit de resulterende wijzigingen met een standaard commitbericht:

`git sed -c '{{zoektekst}}' '{{vervangtekst}}'`

- Vervang de opgegeven tekst met `regex`:

`git sed -f g '{{zoektekst}}' '{{vervangtekst}}'`

- Vervang een specifieke tekst in alle bestanden onder een opgegeven map:

`git sed '{{zoektekst}}' '{{vervangtekst}}' -- {{pad/naar/map}}`
