# bootctl

> Controlla le impostazioni di avvio del firmware EFI e gestisci il boot loader.
> Vedi anche: `kernel-install`.
> Maggiori informazioni: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Mostra informazioni sul firmware di sistema e sui boot loader:

`bootctl`

- Mostra tutte le voci di avvio disponibili:

`bootctl list`

- Imposta una voce di avvio come predefinita:

`sudo bootctl set-default {{id_voce}}`

- Imposta un flag per avviare il firmware di sistema al prossimo avvio (simile a `sudo systemctl reboot --firmware-setup`):

`sudo bootctl reboot-to-firmware true`

- Specifica il percorso della partizione di sistema EFI (predefinito `/efi/`, `/boot/` o `/boot/efi`):

`bootctl --esp-path /{{percorso/della/partizione_di_sistema_efi}}/`

- Installa `systemd-boot` nella partizione di sistema EFI:

`sudo bootctl install`

- Rimuovi tutte le versioni installate di `systemd-boot` dalla partizione di sistema EFI:

`sudo bootctl remove`
