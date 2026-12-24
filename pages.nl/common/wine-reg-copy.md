# wine reg copy

> Kopieer een registersleutel naar een nieuwe locatie in het Wine-register.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/reg-copy>.

- Kopieer een registersleutel naar een nieuwe locatie:

`wine reg copy '{{HKEY_CURRENT_USER\pad\naar\bronsleutel}}' '{{HKEY_CURRENT_USER\pad\naar\doelsleutel}}'`

- Kopieer recursief een sleutel met al zijn subsleutels ([s]) en waarden:

`wine reg copy '{{HKEY_CURRENT_USER\pad\naar\bronsleutel}}' '{{HKEY_CURRENT_USER\pad\naar\doelsleutel}}' /s`

- Overschrijf de bestemming geforceerd ([f]) zonder om bevestiging te vragen:

`wine reg copy '{{HKEY_CURRENT_USER\pad\naar\bronsleutel}}' '{{HKEY_CURRENT_USER\pad\naar\doelsleutel}}' /f`

- Kopieer een sleutel recursief en geforceerd ([f]) en overschrijf de bestemming:

`wine reg copy '{{HKEY_CURRENT_USER\pad\naar\bronsleutel}}' '{{HKEY_CURRENT_USER\pad\naar\doelsleutel}}' /s /f`

- Toon de help:

`wine reg copy /?`
