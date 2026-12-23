# lvmconfig

> Показывать и изменять информацию о конфигурации LVM.
> Больше информации: <https://manned.org/lvmconfig>.

- Показать действующую конфигурацию (после объединения всех источников конфигурации):

`lvmconfig --typeconfig current --mergedconfig`

- Показать только настройки, отличающиеся от значений по умолчанию:

`lvmconfig --typeconfig diff`

- Вывести список всех ключей конфигурации:

`lvmconfig {{[-l|--list]}}`

- Показать конфигурацию по умолчанию с полными комментариями и дополнительными отступами:

`lvmconfig --typeconfig default --withcomments --withspaces`

- Проверить полную объединённую конфигурацию и вывести ошибки:

`lvmconfig --mergedconfig --validate`

- Записать текущую действующую конфигурацию в файл:

`lvmconfig --typeconfig current {{[-f|--file]}} {{путь/к/output.conf}}`
