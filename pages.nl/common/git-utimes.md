# git utimes

> Wijzig de wijzigingstijd van bestanden naar hun laatste commitdatum. Raakt bestanden in de werkmap of index niet aan.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-utimes>.

- Wijzig de wijzigingstijd van alle bestanden naar hun laatste commitdatum:

`git utimes`

- Wijzig de wijzigingstijd van bestanden die nieuwer zijn dan hun laatste commitdatum en behoud de oorspronkelijke wijzigingstijd van bestanden die vanuit de lokale repository zijn gecommit:

`git utimes --newer`
