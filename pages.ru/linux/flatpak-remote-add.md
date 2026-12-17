# flatpak remote-add

> Добавлять удалённый репозиторий в конфигурацию Flatpak.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-add>.

- Добавить удалённый репозиторий:

`flatpak remote-add {{имя_источника}} {{URL_источника}}`

- Добавить удалённый репозиторий, только если он ещё не существует:

`flatpak remote-add --if-not-exists {{имя_источника}} {{URL_источника}}`

- Добавить удалённый репозиторий только для текущего пользователя:

`flatpak remote-add {{[-u|--user]}} {{имя_источника}} {{URL_источника}}`

- Добавить удалённый репозиторий из файла `.flatpakrepo` или URL:

`flatpak remote-add {{имя_источника}} {{путь/к/файлу.flatpakrepo|https://example.com/file.flatpakrepo}}`
