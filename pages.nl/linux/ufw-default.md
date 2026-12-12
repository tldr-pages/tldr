# ufw default

> Wijzig het standaardbeleid voor verkeer op basis van de richting.
> Meer informatie: <https://manned.org/ufw>.

- Sta verkeer in een bepaalde richting toe:

`sudo ufw default allow {{incoming|outgoing|routed}}`

- Weiger verkeer in een bepaalde richting:

`sudo ufw default deny {{incoming|outgoing|routed}}`

- Wijs verkeer in een bepaalde richting af:

`sudo ufw default reject {{incoming|outgoing|routed}}`
