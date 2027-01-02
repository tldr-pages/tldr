# git column

> Toon gegevens in kolommen.
> Meer informatie: <https://git-scm.com/docs/git-column>.

- Formatteer `stdin` als meerdere kolommen:

`ls | git column --mode={{column}}`

- Formatteer `stdin` als meerdere kolommen met een maximale breedte van `100`:

`ls | git column --mode=column --width=100`

- Formatteer `stdin` als meerdere kolommen met een maximale opvulling van `30`:

`ls | git column --mode=column --padding=30`
