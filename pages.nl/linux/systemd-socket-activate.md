# systemd-socket-activate

> Socketactivatie voor systemd-services.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-socket-activate.html>.

- Activeer een service wanneer er verbinding wordt gemaakt met een specifieke socket:

`systemd-socket-activate {{pad/naar/socket.service}}`

- Activeer meerdere sockets voor een service:

`systemd-socket-activate {{pad/naar/socket1.service}} {{pad/naar/socket2.service}}`

- Geef omgevingsvariabelen door aan de service die wordt geactiveerd:

`{{SYSTEMD_SOCKET_ACTIVATION=1}} systemd-socket-activate {{pad/naar/socket.service}}`

- Activeer een service samen met een notificatiesocket:

`systemd-socket-activate {{pad/naar/socket.socket}} {{pad/naar/service.service}}`

- Activeer een service met een opgegeven poort:

`systemd-socket-activate {{pad/naar/socket.service}} {{[-l|--listen]}} {{8080}}`
