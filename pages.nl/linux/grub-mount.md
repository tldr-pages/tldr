# grub-mount

> Koppel een bestandssysteem of image van een bestandssysteem alleen-lezen aan met de bestandssysteemstuurprogramma's van GRUB.
> Meer informatie: <https://www.gnu.org/software/grub/manual/grub/grub.html#Invoking-grub_002dmount>.

- Koppel een blokapparaat of image van een bestandssysteem aan een koppelpunt:

`grub-mount {{/dev/sdXY}} {{/mnt}}`

- Koppel de tweede partitie van een volledige schijfimage aan; `-r` geeft het partitienummer in de image aan:

`grub-mount {{[-r|--root]}} {{2}} {{schijf.img}} {{/mnt}}`

- Koppel een versleuteld apparaat aan en vraag om een wachtwoordzin:

`grub-mount {{[-C|--crypto]}} {{/dev/sdXY}} {{/mnt}}`

- Laad een ZFS-versleutelingssleutel uit een bestand:

`grub-mount {{[-K|--zfs-key]}} /{{pad/naar/zfs.key}} {{/dev/sdX}} {{/mnt}}`

- Toon debuguitvoer voor een overeenkomende categorie:

`grub-mount {{[-d|--debug]}} {{tekenreeks}} {{image}} {{/mnt}}`

- Schakel uitgebreide uitvoer in:

`grub-mount {{[-v|--verbose]}} {{image}} {{/mnt}}`

- Toon de help:

`grub-mount {{[-?|--help]}}`

- Toon de versie:

`grub-mount --version`
