# bootctl

> Steuert EFI-Firmware-Booteinstellungen und verwaltet den Bootloader.
> Siehe auch: `kernel-install`.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Zeige Informationen über die Systemfirmware und die Bootloader an:

`bootctl`

- Zeige alle verfügbaren Bootloader-Einträge an:

`bootctl list`

- Lege einen Booteintrag als Standard für den Systemstart fest:

`sudo bootctl set-default {{eintrags_id}}`

- Setze ein Flag, um beim nächsten Start in die Systemfirmware zu booten (ähnlich wie `sudo systemctl reboot --firmware-setup`):

`sudo bootctl reboot-to-firmware true`

- Gib den Pfad zur EFI-Systempartition an (standardmäßig `/efi/`, `/boot/` oder `/boot/efi`):

`bootctl --esp-path /{{pfad/zur/efi_systempartition}}/`

- Installiere `systemd-boot` in die EFI-Systempartition:

`sudo bootctl install`

- Entferne alle installierten Versionen von `systemd-boot` aus der EFI-Systempartition:

`sudo bootctl remove`

- Prüfe, ob `systemd-boot` in der EFI-Systempartition installiert ist:

`sudo bootctl is-installed`
