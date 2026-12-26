# flatpak mask

> Маскировать обновления и автоматическую установку.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-mask>.

- Игнорировать обновления для определённого Flatpak:

`flatpak mask {{com.example.app}}`

- Отменить игнорирование обновлений:

`flatpak mask --remove {{com.example.app}}`

- Вывести список всех замаскированных шаблонов:

`flatpak mask {{--system|--user}}`
