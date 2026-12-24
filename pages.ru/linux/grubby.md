# grubby

> Инструмент для настройки загрузчиков `grub` и `zipl`.
> Больше информации: <https://manned.org/grubby.8>.

- Добавить аргументы загрузки ядра ко всем записям меню ядра:

`sudo grubby --update-kernel=ALL --args '{{quiet console=ttyS0}}'`

- Удалить существующие аргументы из записи для ядра по умолчанию:

`sudo grubby --update-kernel=DEFAULT --remove-args {{quiet}}`

- Вывести список всех записей меню ядра:

`sudo grubby --info=ALL`
