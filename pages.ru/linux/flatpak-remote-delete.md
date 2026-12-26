# flatpak remote-delete

> Удалять удалённый репозиторий из конфигурации Flatpak.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-delete>.

- Удалить удалённый репозиторий:

`flatpak remote-delete {{имя_источника}}`

- Удалить удалённый репозиторий из пользовательской конфигурации:

`flatpak remote-delete {{[-u|--user]}} {{имя_источника}}`

- Удалить удалённый репозиторий из системной конфигурации по умолчанию:

`flatpak remote-delete --system {{имя_источника}}`

- Принудительно удалить используемый удалённый репозиторий:

`flatpak remote-delete --force {{имя_источника}}`
