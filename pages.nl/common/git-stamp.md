# git stamp

> Stempel het laatste commitbericht, met de mogelijkheid om te verwijzen naar issuenummers uit je bugtracker of te linken naar de reviewpagina.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-stamp>.

- Stempel het laatste commitbericht met een verwijzing naar het issuenummer uit je bugtracker:

`git stamp {{issuenummer}}`

- Stempel het laatste commitbericht met een link naar de reviewpagina:

`git stamp {{Review https://example.org/path/to/review}}`

- Stempel het laatste commitbericht en vervang eerdere issues door een nieuw issue:

`git stamp {{[-r|--replace]}} {{issuenummer}}`
