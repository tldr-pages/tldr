# aa-decode

> Decodeer AppArmor-auditlogs naar een voor mensen leesbaar formaat.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-decode.8>.

- Decodeer een hexadecimale tekenreeks:

`aa-decode {{hexreeks}}`

- Decodeer een logbestand:

`sudo aa-decode {{logbestand}}`

- Decodeer logs vanuit `stdin` (bijv. een omgeleid bestand):

`sudo aa-decode - <{{logbestand}}`

- Toon help:

`aa-decode {{[-h|--help]}}`
