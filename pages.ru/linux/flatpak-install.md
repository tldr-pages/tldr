# flatpak install

> Устанавливать Flatpak-приложения и среды выполнения.
> Смотрите также: `flatpak`, `flatpak update`, `flatpak run`.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-install>.

- Установить приложение из удалённого источника:

`flatpak install {{имя_источника}} {{com.example.app}}`

- Установить приложение только для текущего пользователя:

`flatpak install {{[-u|--user]}} {{имя_источника}} {{com.example.app}}`

- Установить определённую ветку приложения:

`flatpak install {{имя_источника}} {{com.example.app}}//{{ветка}}`

- Установить приложение из файла `.flatpakref` или URL:

`flatpak install --from {{путь/к/файлу.flatpakref|https://example.com/file.flatpakref}}`

- Установить приложение из файла пакета `.flatpak`:

`flatpak install --bundle {{путь/к/файлу.flatpak}}`

- Переустановить уже установленное приложение:

`flatpak install --reinstall {{имя_источника}} {{com.example.app}}`

- Обновить приложение вместо предупреждения, если оно уже установлено:

`flatpak install --or-update {{имя_источника}} {{com.example.app}}`

- Установить приложение без запроса подтверждения:

`flatpak install {{[-y|--assumeyes]}} {{имя_источника}} {{com.example.app}}`
