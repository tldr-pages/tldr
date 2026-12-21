# bootctl reboot-to-firmware

> Request a reboot into the EFI firmware setup interface on the next boot.
> See also: `bootctl`, `systemctl reboot`.
> > More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Boot into the firmware setup on the next reboot:

`sudo bootctl reboot-to-firmware {{true}}`

- Cancel a previously requested reboot into the firmware setup:

`sudo bootctl reboot-to-firmware {{false}}`
