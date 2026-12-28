# nmcli networking

> Управлять статусом сети NetworkManager.
> Больше информации: <https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html#networking>.

- Показать статус сети NetworkManager:

`nmcli {{[n|networking]}}`

- Включить или отключить сеть и все интерфейсы, управляемые NetworkManager:

`nmcli {{[n|networking]}} {{on|off}}`

- Показать последнее известное состояние подключения:

`nmcli {{[n|networking]}} {{[c|connectivity]}}`

- Показать текущее состояние подключения:

`nmcli {{[n|networking]}} {{[c|connectivity]}} {{[c|check]}}`
