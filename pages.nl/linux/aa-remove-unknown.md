# aa-remove-unknown

> Verwijder AppArmor-profielen die niet meer in de configuratiemap aanwezig zijn.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-remove-unknown.8>.

- Simuleer het verwijderen van profielen en toon welke verwijderd zouden worden:

`sudo aa-remove-unknown -n`

- Verwijder de profielen daadwerkelijk:

`sudo aa-remove-unknown`

- Toon help:

`aa-remove-unknown {{[-h|--help]}}`
