# qm remote-migrate

> Migreer een virtuele machine naar een externe Proxmox-host of -cluster.
> Meer informatie: <https://pve.proxmox.com/pve-docs/qm.1.html#cli_qm_remote-migrate>.

- Migreer een VM naar een externe host:

`qm remote-migrate {{vmid}} {{doel_vmid}} 'apitoken=PVEAPIToken={{gebruiker}}@{{realm}}!{{token}}={{secret}},host={{adres}},fingerprint={{fingerprint}}' --target-bridge {{bridge}} --target-storage {{opslag}}`

- Migreer een draaiende VM met live-migratie:

`qm remote-migrate {{vmid}} {{doel_vmid}} 'apitoken=PVEAPIToken={{gebruiker}}@{{realm}}!{{token}}={{secret}},host={{adres}},fingerprint={{fingerprint}}' --target-bridge {{bridge}} --target-storage {{opslag}} --online`

- Verwijder de bron-VM na een geslaagde migratie:

`qm remote-migrate {{vmid}} {{doel_vmid}} 'apitoken=PVEAPIToken={{gebruiker}}@{{realm}}!{{token}}={{secret}},host={{adres}},fingerprint={{fingerprint}}' --target-bridge {{bridge}} --target-storage {{opslag}} --delete 1`

- Beperk de migratiebandbreedte:

`qm remote-migrate {{vmid}} {{doel_vmid}} 'apitoken=PVEAPIToken={{gebruiker}}@{{realm}}!{{token}}={{secret}},host={{adres}},fingerprint={{fingerprint}}' --target-bridge {{bridge}} --target-storage {{opslag}} --bwlimit {{waarde}}`

- Gebruik dezelfde bridge- en opslagnamen op het doel:

`qm remote-migrate {{vmid}} {{doel_vmid}} 'apitoken=PVEAPIToken={{gebruiker}}@{{realm}}!{{token}}={{secret}},host={{adres}},fingerprint={{fingerprint}}' --target-bridge 1 --target-storage 1`

- Maak verbinding met een externe API op een aangepaste poort:

`qm remote-migrate {{vmid}} {{doel_vmid}} 'apitoken=PVEAPIToken={{gebruiker}}@{{realm}}!{{token}}={{secret}},host={{adres}},fingerprint={{fingerprint}},port={{poort}}' --target-bridge {{bridge}} --target-storage {{opslag}}`
