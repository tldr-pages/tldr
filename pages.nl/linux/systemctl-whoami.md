# systemctl whoami

> Toon eenheden waartoe processen behoren.
> Als er geen PID is opgegeven, wordt de eenheid getoond waarin het `systemctl`-commando zelf wordt uitgevoerd.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#whoami%20%5BPID%E2%80%A6%5D>.

- Toon de eenheid van de huidige shell (waarin `systemctl` draait):

`systemctl whoami`

- Toon de eenheid van de huidige shell in de gebruikersservicemanager (services die voor je inlogsessie worden beheerd):

`systemctl whoami --user`

- Toon de eenheid waartoe een specifiek proces behoort:

`systemctl whoami {{proces_id}}`

- Toon de eenheden van meerdere processen:

`systemctl whoami {{proces_id1 proces_id2 ...}}`
