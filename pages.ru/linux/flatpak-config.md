# flatpak config

> Управлять конфигурацией Flatpak.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-config>.

- Вывести список всех настроек конфигурации:

`flatpak config --list`

- Показать значение определённой настройки конфигурации:

`flatpak config --get {{ключ}}`

- Задать настройку конфигурации:

`flatpak config --set {{ключ}} {{значение}}`

- Удалить настройку конфигурации:

`flatpak config --unset {{ключ}}`

- Вывести список системных настроек конфигурации вместо пользовательских:

`flatpak config --system --list`
