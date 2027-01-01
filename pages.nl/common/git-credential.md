# git credential

> Haal gebruikersgegevens op en sla ze op.
> Meer informatie: <https://git-scm.com/docs/git-credential>.

- Toon inloggegevens, waarbij de gebruikersnaam en het wachtwoord uit configuratiebestanden worden gehaald:

`echo "{{url=http://example.com}}" | git credential fill`

- Stuur inloggegevens naar alle geconfigureerde credential helpers om ze voor later gebruik op te slaan:

`echo "{{url=http://example.com}}" | git credential approve`

- Wis de opgegeven inloggegevens uit alle geconfigureerde credential helpers:

`echo "{{url=http://example.com}}" | git credential reject`
