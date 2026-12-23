# systemctl mask

> Koppel eenheden aan `/dev/null` zodat ze niet gestart kunnen worden.
> Zie ook: `systemctl revert`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#mask%20UNIT%E2%80%A6>.

- Maskeer een service:

`systemctl mask {{servicenaam}}`

- Zorg dat de service wordt gestopt tijdens het maskeren:

`systemctl mask {{servicenaam}} --now`

- Maskeer een gebruikersservice:

`systemctl mask {{servicenaam}} --user`
