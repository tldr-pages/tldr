# systemctl mount-image

> Koppel een imagebestand aan in de mount-namespace van een eenheid.
> Alleen ondersteund voor eenheden die in een mount-ruimte draaien, d.w.z. met `RootImage=`, `PrivateMounts=`, enz.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#mount-image%20UNIT%20IMAGE%20%5BPATH%20%5BPARTITION_NAME:MOUNT_OPTIONS%5D%5D>.

- Koppel een image aan op een specifiek pad in de mount-namespace van de eenheid:

`systemctl mount-image {{eenheid}} /{{pad/naar/image}} /{{pad/naar/map_in_eenheid}}`

- Koppel de `root`-partitie van de image aan met de opties alleen-lezen en no-setuid:

`systemctl mount-image {{eenheid}} /{{pad/naar/image}} /{{pad/naar/map_in_eenheid}} root:ro,nosuid`

- Maak de doelmap aan voordat er wordt aangekoppeld:

`systemctl mount-image --mkdir {{eenheid}} /{{pad/naar/image}} /{{pad/naar/map_in_eenheid}}`

- Koppel een image alleen-lezen aan:

`systemctl mount-image --read-only {{eenheid}} /{{pad/naar/image}} /{{pad/naar/map_in_eenheid}}`
