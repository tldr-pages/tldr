# systemctl unmask

> Demaskeer eenheden zodat ze weer gestart kunnen worden.
> Dit maakt het effect van `systemctl mask` ongedaan.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#unmask%20UNIT%E2%80%A6>.

- Demaskeer een service:

`systemctl unmask {{servicenaam}}`

- Demaskeer een service en start deze direct:

`systemctl unmask {{servicenaam}} --now`

- Demaskeer een gebruikersservice:

`systemctl unmask {{servicenaam}} --user`
