# systemctl list-machines

> Toon de host en alle draaiende lokale virtuele machines of containers met hun status.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#list-machines%20PATTERN%E2%80%A6>.

- Toon alle machines (host en draaiende containers/VM's):

`systemctl list-machines`

- Toon een specifieke machine:

`systemctl list-machines {{machine}}`

- Toon meerdere overeenkomende machines:

`systemctl list-machines {{machine_1 machine_2 ...}}`

- Filter machines met jokertekenpatronen, d.w.z. een `glob`:

`systemctl list-machines {{patroon}}`
