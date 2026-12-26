# flatpak history

> Показывать историю изменений установок Flatpak в системе.
> Смотрите также: `journalctl`.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-history>.

- Вывести все записи истории Flatpak:

`flatpak history`

- Вывести записи истории для текущего пользователя вместо системных:

`flatpak history {{[-u|--user]}}`

- Вывести записи истории начиная с определённой даты или времени:

`flatpak history --since {{время}}`

- Вывести записи истории до определённой даты или времени:

`flatpak history --until {{время}}`

- Вывести записи истории, начиная с самых новых изменений:

`flatpak history --reverse`

- Показать определённые столбцы информации:

`flatpak history --columns {{application,change,time,...}}`
