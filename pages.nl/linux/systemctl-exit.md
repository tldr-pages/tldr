# systemctl exit

> Vraag de servicemanager om af te sluiten.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#exit%20EXIT_CODE>.

- Sluit de gebruikersservicemanager af:

`systemctl exit --user`

- Sluit de gebruikersservicemanager af met een specifieke afsluitcode:

`systemctl exit {{code}} --user`

- Vraag de servicemanager van de container om af te sluiten (equivalent van `systemctl poweroff` als je niet in een container zit):

`systemctl exit`
