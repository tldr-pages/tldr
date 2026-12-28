# systemd-nspawn

> Start een commando of besturingssysteem in een lichtgewicht container.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-nspawn.html>.

- Voer een commando uit in een container:

`systemd-nspawn {{[-D|--directory]}} {{pad/naar/container_root}}`

- Draai een volledig Linux-besturingssysteem in een container:

`systemd-nspawn {{[-b|--boot]}} {{[-D|--directory]}} {{pad/naar/container_root}}`

- Voer het opgegeven commando uit als PID 2 in de container (in plaats van PID 1) met een stub-initproces:

`systemd-nspawn {{[-D|--directory]}} {{pad/naar/container_root}} {{[-a|--as-pid2]}}`

- Geef de machinenaam en hostnaam op:

`systemd-nspawn {{[-M|--machine]}} {{container_naam}} --hostname {{container_host}} {{[-D|--directory]}} {{pad/naar/container_root}}`
