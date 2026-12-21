# flatpak remote-info

> Показывать информацию о приложении или среде выполнения в удалённом репозитории.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-info>.

- Показать информацию о Flatpak:

`flatpak remote-info {{имя_источника}} {{com.example.app}}`

- Показать лог предыдущих версий в удалённом репозитории:

`flatpak remote-info --log {{имя_источника}} {{com.example.app}}`

- Показать информацию об определённом коммите, а не о последней версии:

`flatpak remote-info --commit {{коммит}} {{имя_источника}} {{com.example.app}}`
