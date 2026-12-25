# systemctl list-timers

> Toon alle actieve systemd-timers.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-timers%20PATTERN%E2%80%A6>.

- Toon alle actieve timers:

`systemctl list-timers`

- Toon alle timers, inclusief inactieve:

`systemctl list-timers {{[-a|--all]}}`

- Toon timers die overeenkomen met een patroon:

`systemctl list-timers {{patroon}}`

- Toon timers met een specifieke status:

`systemctl list-timers --state {{active|inactive|failed|...}}`
