# nxc nfs

> Voer pentests uit op NFS-servers en buit ze uit. Ondersteunt momenteel alleen de anonieme modus.
> Meer informatie: <https://www.netexec.wiki/nfs-protocol/enumeration>.

- Detecteer de versie van een externe NFS-server:

`nxc nfs {{192.168.178.0/24}}`

- Toon de beschikbare NFS-shares:

`nxc nfs {{192.168.178.2}} --shares`

- Inventariseer de beschikbare shares recursief tot de opgegeven diepte:

`nxc nfs {{192.168.178.2}} --enum-shares {{5}}`

- Download het opgegeven externe bestand:

`nxc nfs {{192.168.178.2}} --get-file {{pad/naar/extern_bestand}} {{pad/naar/lokaal_bestand}}`

- Upload het opgegeven lokale bestand naar de externe share:

`nxc nfs {{192.168.178.2}} --put-file {{pad/naar/lokaal_bestand}} {{pad/naar/extern_bestand}}`
