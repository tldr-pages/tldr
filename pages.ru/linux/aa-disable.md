# aa-disable

> Отключать политики безопасности AppArmor.
> Смотрите также: `aa-complain`, `aa-enforce`, `aa-status`.
> Больше информации: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-disable.8>.

- Отключить профиль:

`sudo aa-disable {{путь/к/профилю1 путь/к/профилю2 ...}}`

- Отключить профили в каталоге (по умолчанию `/etc/apparmor.d`):

`sudo aa-disable --dir {{путь/к/профилям}}`
