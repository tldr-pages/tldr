# flatpak ps

> Выводить список запущенных экземпляров Flatpak.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-ps>.

- Вывести список запущенных экземпляров:

`flatpak ps`

- Показать идентификатор приложения и идентификатор процесса песочницы для каждого экземпляра:

`flatpak ps --columns application,child-pid`

- Показать среду выполнения и её ветку рядом с идентификатором каждого приложения:

`flatpak ps --columns application,runtime,runtime-branch`

- Вывести список доступных столбцов:

`flatpak ps --columns help`
