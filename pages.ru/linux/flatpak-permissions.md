# flatpak permissions

> Выводить список разрешений, предоставленных приложениям в хранилище разрешений, таких как для уведомлений или снимков экрана.
> Смотрите также: `flatpak`, `flatpak override`.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-permissions>.

- Вывести список всех записей разрешений:

`flatpak permissions`

- Вывести список записей разрешений в определённой таблице:

`flatpak permissions {{notifications|screenshot|background|...}}`

- Вывести список записей разрешений для определённого идентификатора в таблице:

`flatpak permissions {{notifications|screenshot|background|...}} {{идентификатор}}`
