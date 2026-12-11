# yadm clone

> Werkt net als `git clone`. Daarnaast kun je extra vlaggen meegeven om je repository te configureren.
> Als er een bootstrap-bestand in de repository staat, wordt gevraagd of je het wilt uitvoeren.
> Zie ook: `git clone`.
> Meer informatie: <https://yadm.io/docs/common_commands>.

- Kloon een bestaande repository:

`yadm clone {{locatie_externe_repository}}`

- Kloon een bestaande repository en voer daarna het bootstrap-bestand uit:

`yadm clone {{locatie_externe_repository}} --bootstrap`

- Kloon een bestaande repository en voer na het klonen het bootstrap-bestand niet uit:

`yadm clone {{locatie_externe_repository}} --no-bootstrap`

- Wijzig de worktree die yadm tijdens het klonen gebruikt:

`yadm clone {{locatie_externe_repository}} --w {{worktree_bestand}}`

- Wijzig de branch waarvan yadm bestanden ophaalt:

`yadm clone {{locatie_externe_repository}} -b {{branch}}`

- Overschrijf een bestaande lokale branch van de repository:

`yadm clone {{locatie_externe_repository}} -f`
