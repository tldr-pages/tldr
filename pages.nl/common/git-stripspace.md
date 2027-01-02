# git stripspace

> Lees tekst (bijv. commitberichten, notities, tags en branchbeschrijvingen) van `stdin` en maak deze schoon op de manier die Git gebruikt.
> Meer informatie: <https://git-scm.com/docs/git-stripspace>.

- Verwijder witruimte uit een bestand:

`cat {{pad/naar/bestand}} | git stripspace`

- Verwijder witruimte en Git-commentaar uit een bestand:

`cat {{pad/naar/bestand}} | git stripspace {{[-s|--strip-comments]}}`

- Zet alle regels in een bestand om naar Git-commentaar:

`git <{{pad/naar/bestand}} stripspace {{[-c|--comment-lines]}}`
