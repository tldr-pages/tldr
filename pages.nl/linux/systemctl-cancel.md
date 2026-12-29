# systemctl cancel

> Annuleer een of meer wachtende taken in de systeembeheerder of gebruikersbeheerder.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#cancel%20JOB%E2%80%A6>.

- Annuleer een taak via het numerieke ID:

`systemctl cancel {{taak_id}}`

- Annuleer meerdere taken:

`systemctl cancel {{taak_id1 taak_id2 ...}}`

- Annuleer alle wachtende taken:

`systemctl cancel`

- Annuleer een taak in de gebruikersservicemanager:

`systemctl cancel {{taak_id}} --user`
