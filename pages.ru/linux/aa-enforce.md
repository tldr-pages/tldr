# aa-enforce

> Переводить профиль AppArmor в принудительный режим.
> Смотрите также: `aa-complain`, `aa-disable`, `aa-status`.
> Больше информации: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-enforce.8>.

- Включить профиль:

`sudo aa-enforce {{[-d|--dir]}} {{путь/к/профилю}}`

- Включить профили:

`sudo aa-enforce {{путь/к/профилю1 путь/к/профилю2 ...}}`
