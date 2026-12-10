# aa-cleanprof

> Ruim AppArmor-beveiligingsprofielen op door ongebruikte regels te verwijderen.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-cleanprof.8>.

- Ruim een profiel op om ongebruikte regels te verwijderen:

`sudo aa-cleanprof {{profielnaam}}`

- Ruim meerdere profielen tegelijk op:

`sudo aa-cleanprof {{profiel1 profiel2 ...}}`

- Geef de map met profielen op:

`sudo aa-cleanprof {{[-d|--dir]}} /{{pad/naar/profielen}} {{profielnaam}}`

- Voer stil uit, zonder vragen:

`sudo aa-cleanprof {{[-s|--silent]}} {{profielnaam}}`

- Voorkom dat het profiel na het opruimen opnieuw wordt geladen:

`sudo aa-cleanprof --no-reload {{profielnaam}}`

- Toon help:

`aa-cleanprof {{[-h|--help]}}`
