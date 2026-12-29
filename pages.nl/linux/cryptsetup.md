# cryptsetup

> Beheer gewone `dm-crypt`- en LUKS-versleutelde (Linux Unified Key Setup) volumes.
> Sommige subcommando's, zoals `luksFormat`, hebben hun eigen gebruiksdocumentatie.
> Meer informatie: <https://manned.org/cryptsetup>.

- Initialiseer een LUKS-volume met een wachtzin (overschrijft alle gegevens op de partitie):

`sudo cryptsetup luksFormat {{/dev/sdXY}}`

- Open een LUKS-volume en maak een ontsleutelde mapping aan op `/dev/mapper/mapping_naam`:

`sudo cryptsetup open {{/dev/sdXY}} {{mapping_naam}}`

- Toon informatie over een mapping:

`sudo cryptsetup status {{mapping_naam}}`

- Verwijder een bestaande mapping:

`sudo cryptsetup close {{mapping_naam}}`

- Wijzig de wachtzin van een LUKS-volume:

`sudo cryptsetup luksChangeKey {{/dev/sdXY}}`

- Toon LUKS-header-informatie en keyslot-metadata van een versleuteld apparaat:

`sudo cryptsetup luksDump {{/dev/sdXY}}`
