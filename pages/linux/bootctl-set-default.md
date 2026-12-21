# bootctl set-default

> Set, override, or remove the default boot entry of systemd-boot, by entry ID or glob pattern.
> See also: `bootctl`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>.

- Set the default entry to boot to (matching an entry ID or glob pattern):

`sudo bootctl set-default {{entry_id}}`

- Set the default entry only for the next boot:

`sudo bootctl set-oneshot {{entry_id}}`

- Remove the configured default and revert to automatic ordering:

`sudo bootctl unset-default`
