# tlmgr conf

> Beheer de TeX Live-configuratie.
> Meer informatie: <https://www.tug.org/texlive/doc/tlmgr.html#conf>.

- Toon de huidige TeX Live-configuratie:

`tlmgr conf`

- Toon de huidige configuratie van `texmf`, `tlmgr` of `updmap`:

`tlmgr conf {{texmf|tlmgr|updmap}}`

- Toon alleen een specifieke configuratie-optie:

`tlmgr conf {{texmf|tlmgr|updmap}} {{configuratiesleutel}}`

- Stel een specifieke configuratie-optie in:

`tlmgr conf {{texmf|tlmgr|updmap}} {{configuratiesleutel}} {{waarde}}`

- Verwijder een specifieke configuratie-optie:

`tlmgr conf {{texmf|tlmgr|updmap}} --delete {{configuratiesleutel}}`

- Schakel het uitvoeren van systeemaanroepen via `\write18` uit:

`tlmgr conf texmf {{shell_escape}} {{0}}`

- Toon alle extra `texmf`-bomen:

`tlmgr conf auxtrees show`
