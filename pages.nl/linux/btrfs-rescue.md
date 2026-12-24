# btrfs rescue

> Probeer een beschadigd btrfs-bestandssysteem te herstellen.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/btrfs-rescue.html>.

- Herbouw de metadata-boom van het bestandssysteem (zeer traag):

`sudo btrfs {{[resc|rescue]}} {{[ch|chunk-recover]}} {{pad/naar/partitie}}`

- Los problemen met de uitlijning van de apparaatgrootte op (bijv. het bestandssysteem kan niet worden aangekoppeld door een afwijkend super total bytes):

`sudo btrfs {{[resc|rescue]}} {{[fix-de|fix-device-size]}} {{pad/naar/partitie}}`

- Herstel een beschadigd superblok vanuit correcte kopieën (herstel de root van de bestandssysteemboom):

`sudo btrfs {{[resc|rescue]}} {{[s|super-recover]}} {{pad/naar/partitie}}`

- Herstel van een onderbroken transactie (lost problemen met het opnieuw afspelen van het log op):

`sudo btrfs {{[resc|rescue]}} {{[z|zero-log]}} {{pad/naar/partitie}}`

- Maak een besturingsapparaat `/dev/btrfs-control` aan wanneer `mknod` niet is geïnstalleerd:

`sudo btrfs {{[resc|rescue]}} {{[c|create-control-device]}}`
