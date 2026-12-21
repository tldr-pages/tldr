# bootctl status

> Show the status of the installed boot loader, EFI boot variables, and firmware.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Show the current boot loader status:

`bootctl status`

- Show status using a specific EFI System Partition path:

`bootctl status --esp-path={{/efi}}`

- Show status using a specific extended boot loader partition path:

`bootctl status --boot-path={{/boot}}`

- Display status in JSON format:

`bootctl status --json={{short|pretty|off}}`

- Display full output without a pager:

`bootctl status --no-pager`
