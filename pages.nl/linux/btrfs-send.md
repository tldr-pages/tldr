# btrfs send

> Draag gegevens (subvolume/snapshot) over van het ene bestandssysteem naar het andere in een stroombaar formaat.
> Opmerking: `send` vereist dat de snapshot alleen-lezen is.
> Zie ook: `btrfs-subvolume`, `btrfs-property`.
> Meer informatie: <https://btrfs.readthedocs.io/en/latest/Send-receive.html>.

- Verstuur een subvolume-snapshot naar een bestand in plaats van `stdout`:

`sudo btrfs send -f {{pad/naar/bestand.btrfs}} {{pad/naar/bron_snapshot}}`

- Herstel een subvolume-snapshot vanuit een bestand in plaats van `stdin`:

`sudo btrfs receive -f {{pad/naar/bestand.btrfs}} {{pad/naar/bestemmingsmap}}`

- Verstuur een subvolume-snapshotstroom en pipe deze naar een ontvangende bestemming:

`sudo btrfs send {{pad/naar/bron_snapshot}} | sudo btrfs receive {{pad/naar/bestemmingsmap}}`

- Verstuur een incrementele update (verschillen tussen de bovenliggende en nieuwe snapshot) naar een bestand:

`sudo btrfs send -p {{pad/naar/bovenliggende_snapshot}} -f {{pad/naar/incrementeel.btrfs}} {{pad/naar/nieuwe_snapshot}}`

- Verstuur een incrementele updatestroom en pipe deze naar een ontvangende bestemming:

`sudo btrfs send -p {{pad/naar/bovenliggende_snapshot}} {{pad/naar/nieuwe_snapshot}} | sudo btrfs receive {{pad/naar/bestemmingsmap}}`

- Verstuur een subvolume-snapshot via SSH (de ontvangende `sudo` moet zijn geconfigureerd voor uitvoering zonder wachtwoord):

`sudo btrfs send {{pad/naar/bron_snapshot}} | ssh {{gebruiker}}@{{host}} "sudo btrfs receive {{pad/naar/bestemmingsmap}}"`

- Dump de metadata van de stroom uit een bestand zonder het bestandssysteem te wijzigen:

`sudo btrfs receive --dump -f {{pad/naar/bestand.btrfs}}`
