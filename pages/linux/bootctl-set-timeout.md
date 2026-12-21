# bootctl set-timeout

> Set the boot loader menu timeout, persistently or only for the next boot.
> See also: `bootctl`, `bootctl set-default`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Set the menu timeout in seconds, persistently:

`sudo bootctl set-timeout {{10}}`

- Set the menu timeout only for the next boot:

`sudo bootctl set-timeout-oneshot {{5}}`

- Revert to the timeout configured in the boot loader configuration file:

`sudo bootctl set-timeout --unset`
