# brew services

> Beheer achtergrondservices met `launchctl` op macOS of `systemctl` op Linux.
> Meer informatie: <https://docs.brew.sh/Manpage#services-subcommand>.

- Toon alle beheerde services van de huidige gebruiker:

`brew services`

- Toon meer informatie over alle beheerde services:

`brew services info --all`

- Start een service direct en registreer deze om bij inloggen (of opstarten) te starten:

`brew services start {{formula}}`

- Stop de service direct en verwijder de registratie om bij inloggen (of opstarten) te starten:

`brew services stop {{formula}}`

- Stop (indien nodig) en start de service direct en registreer deze om bij inloggen (of opstarten) te starten:

`brew services restart {{formula}}`

- Verwijder alle ongebruikte services:

`brew services cleanup`
