# systemctl soft-reboot

> Sluit userspace af en herstart het, waarbij de kernel blijft draaien.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#soft-reboot>.

- Voer direct een zachte herstart uit:

`systemctl soft-reboot`

- Forceer een zachte herstart:

`systemctl soft-reboot {{[-f|--force]}}`

- Plan een zachte herstart op een specifiek tijdstip:

`systemctl soft-reboot --when "{{tijdstempel}}"`

- Annuleer een geplande zachte herstart:

`systemctl soft-reboot --when cancel`
