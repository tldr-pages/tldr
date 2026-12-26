# flatpak remotes

> Выводить список удалённых репозиториев, настроенных для Flatpak.
> Смотрите также: `flatpak`, `flatpak-remote-info`.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remotes>.

- Вывести список настроенных удалённых репозиториев как для пользовательских, так и для системных установок:

`flatpak remotes`

- Вывести список удалённых репозиториев со всеми подробностями:

`flatpak remotes {{[-d|--show-details]}}`

- Вывести список удалённых репозиториев, включая отключённые:

`flatpak remotes --show-disabled`

- Вывести список удалённых репозиториев только установки текущего пользователя:

`flatpak remotes {{[-u|--user]}}`

- Показать определённые столбцы информации:

`flatpak remotes --columns {{name,url,priority,...}}`

- Вывести список доступных столбцов:

`flatpak remotes --columns help`
