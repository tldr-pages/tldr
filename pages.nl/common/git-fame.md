# git fame

> Toon bijdragen aan een Git-repository op een overzichtelijke manier.
> Meer informatie: <https://manned.org/git-fame>.

- Bereken de bijdragen voor de huidige Git-repository:

`git fame`

- Sluit bestanden/mappen uit die overeenkomen met de opgegeven `regex`:

`git fame --excl "{{regex}}"`

- Bereken bijdragen die na de opgegeven datum zijn geleverd:

`git fame --since "{{3 weeks ago|2021-05-13}}"`

- Toon bijdragen in het opgegeven formaat:

`git fame --format {{pipe|yaml|json|csv|tsv}}`

- Toon bijdragen per bestandsextensie:

`git fame {{[-t|--bytype]}}`

- Negeer wijzigingen in witruimte:

`git fame {{[-w|--ignore-whitespace]}}`

- Detecteer verplaatsingen en kopieën van regels tussen bestanden:

`git fame -C`

- Detecteer verplaatsingen en kopieën van regels binnen bestanden:

`git fame -M`
