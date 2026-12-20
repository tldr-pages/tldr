# flatpak search

> Искать Flatpak-приложения и среды выполнения в настроенных удалённых репозиториях.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-search>.

- Найти приложение или среду выполнения:

`flatpak search "{{текст}}"`

- Выполнить поиск только в удалённых репозиториях текущего пользователя:

`flatpak search {{[-u|--user]}} "{{текст}}"`

- Показать определённые столбцы для каждого результата:

`flatpak search --columns {{name,application,version,...}} "{{текст}}"`
