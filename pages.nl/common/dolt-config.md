# dolt config

> Lees en schrijf lokale (per repository) en globale (per gebruiker) Dolt-configuratievariabelen.
> Meer informatie: <https://docs.dolthub.com/cli-reference/cli#dolt-config>.

- Toon alle lokale en globale configuratie-opties en hun waarden:

`dolt config --list`

- Toon de waarde van een lokale of globale configuratievariabele:

`dolt config --get {{naam}}`

- Wijzig de waarde van een lokale configuratievariabele en maak deze aan als deze niet bestaat:

`dolt config --add {{naam}} {{waarde}}`

- Wijzig de waarde van een globale configuratievariabele en maak deze aan als deze niet bestaat:

`dolt config --global --add {{naam}} {{waarde}}`

- Verwijder een lokale configuratievariabele:

`dolt config --unset {{naam}}`

- Verwijder een globale configuratievariabele:

`dolt config --global --unset {{naam}}`
