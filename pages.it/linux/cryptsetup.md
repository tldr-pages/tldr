# cryptsetup

> Gestisce volumi crittografati `dm-crypt` e LUKS (Linux Unified Key Setup).
> Alcuni sottocomandi come `luksFormat` hanno la propria documentazione d'uso.
> Maggiori informazioni: <https://manned.org/cryptsetup>.

- Inizializza un volume LUKS con una passphrase (sovrascrive tutti i dati sulla partizione):

`sudo cryptsetup luksFormat {{/dev/sdXY}}`

- Apre un volume LUKS e crea un mapping decrittografato su `/dev/mapper/mapping_name`:

`sudo cryptsetup open {{/dev/sdXY}} {{nome_mapping}}`

- Mostra informazioni su un mapping:

`sudo cryptsetup status {{nome_mapping}}`

- Rimuove un mapping esistente:

`sudo cryptsetup close {{nome_mapping}}`

- Cambia la passphrase di un volume LUKS:

`sudo cryptsetup luksChangeKey {{/dev/sdXY}}`

- Mostra le informazioni dell'intestazione LUKS e i metadati degli slot di chiave di un dispositivo crittografato:

`sudo cryptsetup luksDump {{/dev/sdXY}}`
