# bootctl set-sysfail

> Set the boot entry (or power-off mode) that is used automatically when the normal boot entry fails to start.
> See also: `bootctl`, `bootctl set-default`.
> > More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Boot into the firmware setup when the system fails to boot:

`sudo bootctl set-sysfail 0`

- Boot a specific entry on boot failure:

`sudo bootctl set-sysfail {{entry_id}}`
