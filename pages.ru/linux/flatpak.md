# flatpak

> Собирать, устанавливать и запускать Flatpak-приложения и среды выполнения.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak>.

- Запустить установленное приложение:

`flatpak run {{com.example.app}}`

- Установить приложение из удалённого источника:

`flatpak install {{имя_источника}} {{com.example.app}}`

- Вывести список установленных приложений, игнорируя среды выполнения:

`flatpak list --app`

- Обновить все установленные приложения и среды выполнения:

`flatpak update`

- Добавить удалённый источник:

`flatpak remote-add --if-not-exists {{имя_источника}} {{URL_источника}}`

- Удалить установленное приложение:

`flatpak remove {{com.example.app}}`

- Удалить все неиспользуемые приложения:

`flatpak remove --unused`

- Показать информацию об установленном приложении:

`flatpak info {{com.example.app}}`
