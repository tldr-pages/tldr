# aa-remove-unknown

> Удалять профили AppArmor, которых больше нет в каталоге конфигурации.
> Больше информации: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-remove-unknown.8>.

- Сымитировать удаление профилей и показать, какие были бы удалены:

`sudo aa-remove-unknown -n`

- Действительно удалить профили:

`sudo aa-remove-unknown`

- Показать справку:

`aa-remove-unknown {{[-h|--help]}}`
