# systemd-stdio-bridge

> Implementeer een proxy tussen `stdin`/`stdout` en een D-Bus.
> Opmerking: Het verwacht bij het starten een open verbinding via `stdin`/`stdout` te ontvangen en maakt een nieuwe verbinding met de opgegeven bus.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-stdio-bridge.html>.

- Stuur `stdin`/`stdout` door naar de lokale systeembus:

`systemd-stdio-bridge`

- Stuur `stdin`/`stdout` door naar de D-Bus van een specifieke gebruiker:

`systemd-stdio-bridge --{{gebruiker}}`

- Stuur `stdin`/`stdout` door naar de lokale systeembus binnen een specifieke container:

`systemd-stdio-bridge {{[-M|--machine]}} {{mijncontainer}}`

- Stuur `stdin`/`stdout` door naar een eigen D-Bus-adres:

`systemd-stdio-bridge {{[-p|--bus-path]}} unix:path=/{{pad/naar/dbus_socket}}`
