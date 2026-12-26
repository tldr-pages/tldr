# mount

> Accedi a un intero filesystem in una directory.
> Vedi anche: `udisksctl`.
> Maggiori informazioni: <https://manned.org/mount.8>.

- Mostra tutti i filesystem montati:

`mount`

- Monta un dispositivo in una directory:

`mount {{percorso/del/file_dispositivo}} {{percorso/della/directory_di_destinazione}}`

- Crea una specifica directory se non esiste e monta un dispositivo in essa:

`mount {{[-m|--mkdir]}} {{percorso/del/file_dispositivo}} {{percorso/della/directory_di_destinazione}}`

- Monta un dispositivo in una directory per uno specifico utente:

`mount {{[-o|--options]}} uid={{id_utente}},gid={{id_gruppo}} {{percorso/del/file_dispositivo}} {{percorso/della/directory_di_destinazione}}`

- Monta un CD-ROM (con file system ISO9660) in `/cdrom` (sola lettura):

`mount {{[-t|--types]}} iso9660 {{[-o|--options]}} ro {{/dev/cdrom}} /cdrom`

- Monta tutti i filesystem definiti in `/etc/fstab`:

`mount {{[-a|--all]}}`

- Monta uno specifico filesystem descritto in `/etc/fstab` (ad esempio `/dev/sda1 /percorso/del/punto_di_mount ext2 defaults 0 2`):

`mount {{percorso/del/punto_di_mount}}`

- Monta una directory in un'altra directory:

`mount {{[-B|--bind]}} {{percorso/della/vecchia_directory}} {{percorso/della/nuova_directory}}`
