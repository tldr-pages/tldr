# systemctl switch-root

> Schakel naar een nieuw root-bestandssysteem en voer een nieuwe systeembeheerder uit.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#switch-root%20ROOT%20INIT>.

- Schakel naar een nieuw root-bestandssysteem en voer het standaard init-systeem ervan uit:

`systemctl switch-root {{pad/naar/nieuwe_root}}`

- Schakel naar een nieuw root-bestandssysteem en voer een specifiek init-binary uit:

`systemctl switch-root {{pad/naar/nieuwe_root}} {{/sbin/init}}`

- Schakel naar een nieuw root-bestandssysteem met uitgebreide uitvoer:

`systemctl switch-root {{pad/naar/nieuwe_root}} {{[-v|--verbose]}}`
