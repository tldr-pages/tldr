# flatpak uninstall

> Удалять Flatpak-приложения и среды выполнения.
> Смотрите также: `flatpak install`, `flatpak update`.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-uninstall>.

- Удалить приложение или среду выполнения:

`flatpak uninstall {{com.example.app}}`

- Удалить приложение из пользовательской установки:

`flatpak uninstall {{[-u|--user]}} {{com.example.app}}`

- Удалить приложение и его данные в `~/.var/app`:

`flatpak uninstall --delete-data {{com.example.app}}`

- Удалить все неиспользуемые приложения и среды выполнения:

`flatpak uninstall --unused`

- Удалить данные всех приложений, которые больше не установлены:

`flatpak uninstall --delete-data`

- Удалить приложение без запроса подтверждения:

`flatpak uninstall {{[-y|--assumeyes]}} {{com.example.app}}`

- Удалить все приложения и среды выполнения:

`flatpak uninstall --all`
