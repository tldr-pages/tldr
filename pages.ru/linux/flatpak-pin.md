# flatpak pin

> Закреплять среды выполнения, чтобы они не удалялись автоматически, когда становятся неиспользуемыми.
> Смотрите также: `flatpak`, `flatpak uninstall`.
> Больше информации: <https://manned.org/flatpak-pin>.

- Вывести список закреплённых шаблонов:

`flatpak pin`

- Закрепить среды выполнения, соответствующие шаблону:

`flatpak pin {{org.freedesktop.Platform//24.08}}`

- Закрепить среду выполнения в установке текущего пользователя:

`flatpak pin {{[-u|--user]}} {{org.freedesktop.Platform//24.08}}`

- Удалить закрепление (шаблон должен точно совпадать с тем, что показывает `flatpak pin`):

`flatpak pin --remove {{org.freedesktop.Platform//24.08}}`
