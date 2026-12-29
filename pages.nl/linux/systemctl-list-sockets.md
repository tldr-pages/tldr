# systemctl list-sockets

> Toon actieve socket-eenheden die momenteel in het geheugen staan, gesorteerd op luisteradres.
> Zie ook: `systemctl list-units`, `systemctl list-unit-files`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-sockets%20PATTERN%E2%80%A6>.

- Toon actieve socket-eenheden die momenteel in het geheugen staan:

`systemctl list-sockets`

- Toon actieve socket-eenheden met hun sockettypen:

`systemctl list-sockets --show-types`

- Toon alle socket-eenheden, inclusief inactieve en mislukte:

`systemctl list-sockets {{[-a|--all]}}`

- Toon socket-eenheden gefilterd op status:

`systemctl list-sockets --state {{active|inactive|failed|...}}`

- Toon socket-eenheden die overeenkomen met een naampatroon:

`systemctl list-sockets {{patroon1 patroon2 ...}}`
