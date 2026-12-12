# steamos-bootdebug

> Beheer het opstartproces van SteamOS.
> Meer informatie: <https://gitlab.com/users/evlaV/projects>.

- Wijzig wat SteamOS toont tijdens het opstarten:

`sudo steamos-bootdebug {{kernel-debug|kernel-quiet|menu|verbose|quiet|status}}`

- Toon de kernel-logging alleen bij de volgende keer opstarten:

`sudo steamos-bootdebug {{kernel-debug-once}}`

- Bepaal of het opstartproces naar een bestand moet loggen:

`sudo steamos-bootdebug log {{enable|disable}}`

- Toon het opgenomen logbestand:

`sudo steamos-bootdebug log show`
