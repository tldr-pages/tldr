# lxc-console

> Koppel aan een container.
> Meer informatie: <https://linuxcontainers.org/lxc/manpages//man1/lxc-console.1.html>.

- Start een console in een container:

`agetty {{[-L|--local-line]}} {{38400}} tty1`

- Verbind met een lxc-console:

`sudo lxc-console {{container_naam}}`

- Sluit `lxc-console` af:

`<Ctrl a><q>`

- Toon de help:

`lxc-console {{[-?|--help]}}`
