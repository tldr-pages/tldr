# bootctl reboot-to-firmware

> Query or set the firmware indication flag to reboot into the system UEFI/BIOS setup menu on the next boot.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Check the current state of the reboot-to-firmware flag:

`bootctl reboot-to-firmware`

- Enable booting into the UEFI/BIOS firmware setup menu on the next reboot:

`sudo bootctl reboot-to-firmware true`

- Disable the reboot-to-firmware flag and restore normal booting:

`sudo bootctl reboot-to-firmware false`
