# flatpak repair

> Проверять установку Flatpak на наличие проблем и исправлять их.
> Примечание: Без привилегий root восстановление системной установки только сообщает о проблемах, как если бы использовался `--dry-run`.
> Смотрите также: `flatpak`.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-repair>.

- Восстановить системную установку:

`sudo flatpak repair`

- Восстановить установку текущего пользователя:

`flatpak repair {{[-u|--user]}}`

- Только сообщить о проблемах без внесения изменений:

`flatpak repair --dry-run`

- Переустановить все приложения и среды выполнения:

`sudo flatpak repair --reinstall-all`
