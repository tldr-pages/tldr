# flatpak update

> Обновлять Flatpak-приложения и среды выполнения.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-update>.

- Обновить все установленные приложения и среды выполнения (используйте `-y` для автоматического подтверждения всех запросов):

`flatpak update`

- Обновить только определённое приложение:

`flatpak update {{com.example.app}}`

- Обновить или откатить до определённого коммита (смотрите также flatpak remote-info и flatpak mask):

`flatpak update --commit {{коммит}} {{com.example.app}}`
