# exo storage

> Beheer de Exoscale Simple Object Storage (SOS)-service.
> Meer informatie: <https://community.exoscale.com/product/storage/object-storage/>.

- Maak een nieuwe SOS-bucket aan:

`exo storage mb {{bucket_naam}}`

- Upload een bestand naar een bucket:

`exo storage put {{pad/naar/bestand}} {{bucket_naam}}/{{prefix/}}`

- Toon de objecten in een bucket:

`exo storage ls {{bucket_naam}}`

- Simuleer het downloaden van een object uit een bucket:

`exo storage get {{bucket_naam}}/{{object_sleutel}} {{pad/naar/lokaal_bestand}} --dry-run`

- Beheer de metadata van een object:

`exo storage metadata add {{bucket_naam}}/{{object_sleutel}} {{sleutel=waarde}}`
