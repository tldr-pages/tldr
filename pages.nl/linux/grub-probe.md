# grub-probe

> Vraag apparaatinformatie op voor een bepaald pad of apparaat.
> Meer informatie: <https://www.gnu.org/software/grub/manual/grub/html_node/Invoking-grub_002dprobe.html>.

- Haal de GRUB-bestandssysteemmodule voor een pad op:

`sudo grub-probe {{[-t|--target]}} fs {{/boot/grub}}`

- Haal het systeemapparaat op dat een pad bevat:

`sudo grub-probe {{[-t|--target]}} device {{/boot/grub}}`

- Haal de GRUB-schijfnaam voor een systeemapparaat op:

`sudo grub-probe {{[-t|--target]}} drive {{/dev/sdX}} {{[-d|--device]}}`

- Haal de UUID van het bestandssysteem op:

`sudo grub-probe {{[-t|--target]}} fs_uuid {{/boot/grub}}`

- Haal het label van het bestandssysteem op:

`sudo grub-probe {{[-t|--target]}} fs_label {{/boot/grub}}`

- Haal de MBR-partitietypecode op (twee hexadecimale cijfers):

`sudo grub-probe {{[-t|--target]}} msdos_parttype {{/dev/sdX}}`

- Vraag informatie op met een aangepaste apparatenkaart:

`sudo grub-probe {{[-t|--target]}} drive {{/boot/grub}} {{[-m|--device-map]}} {{pad/naar/aangepaste_apparaten.map}}`
