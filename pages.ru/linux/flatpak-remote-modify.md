# flatpak remote-modify

> Изменять параметры существующего удалённого репозитория.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-modify>.

- Изменить URL удалённого репозитория:

`flatpak remote-modify --url {{URL_источника}} {{имя_источника}}`

- Отключить удалённый репозиторий:

`flatpak remote-modify --disable {{имя_источника}}`

- Включить удалённый репозиторий:

`flatpak remote-modify --enable {{имя_источника}}`

- Отключить удалённый репозиторий в пользовательской конфигурации:

`flatpak remote-modify {{[-u|--user]}} --disable {{имя_источника}}`
