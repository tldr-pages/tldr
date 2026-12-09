# aa-complain

> Переводить политику AppArmor в режим предупреждений.
> Смотрите также: `aa-disable`, `aa-enforce`, `aa-status`.
> Больше информации: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-complain.8>.

- Перевести политику в режим предупреждений:

`sudo aa-complain {{путь/к/профилю1 путь/к/профилю2 ...}}`

- Перевести политики в режим предупреждений:

`sudo aa-complain {{[-d|--dir]}} {{путь/к/профилям}}`
