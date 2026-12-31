# nmcli agent

> Запускать `nmcli` в качестве агента секретов или агента polkit NetworkManager.
> Больше информации: <https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html#agent>.

- Зарегистрировать `nmcli` как агента секретов и ожидать запросов секретов:

`nmcli {{[a|agent]}} {{[s|secret]}}`

- Зарегистрировать `nmcli` как агента polkit и ожидать запросов авторизации:

`nmcli {{[a|agent]}} {{[p|polkit]}}`

- Зарегистрировать `nmcli` как агента секретов и агента polkit:

`nmcli {{[a|agent]}} {{[a|all]}}`
