# systemctl link

> Koppel een eenheidsbestand buiten het zoekpad voor eenheidsbestanden aan het zoekpad.
> Zie ook: `systemctl disable`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#link%20PATH%E2%80%A6>.

- Koppel een eenheidsbestand om het beschikbaar te maken voor systemd-commando's:

`systemctl link {{pad/naar/service}}`

- Koppel meerdere eenheidsbestanden tegelijk:

`systemctl link {{pad/naar/service1 pad/naar/service2 ...}}`
