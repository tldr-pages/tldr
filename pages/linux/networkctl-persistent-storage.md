# networkctl persistent-storage

> Notify `systemd-networkd.service` whether persistent storage (`/var/lib/systemd/network/`) is ready.
> The boolean argument can be `true`/`false`, `yes`/`no`, or `1`/`0`.
> Note: This command is normally called by `systemd-networkd-persistent-storage.service` rather than manually by users or administrators.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#persistent-storage%20BOOL>.

- Notify `systemd-networkd.service` that persistent storage is ready:

`sudo networkctl persistent-storage true`

- Notify `systemd-networkd.service` that persistent storage is not ready:

`sudo networkctl persistent-storage false`
