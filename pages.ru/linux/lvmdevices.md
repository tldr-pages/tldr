# lvmdevices

> Управлять файлом устройств LVM, содержащим список блочных устройств, допущенных для физических томов.
> Больше информации: <https://manned.org/lvmdevices>.

- Вывести список устройств, записанных в файле устройств:

`sudo lvmdevices`

- Добавить устройство в файл устройств:

`sudo lvmdevices --adddev {{/dev/sdXN}}`

- Удалить устройство из файла устройств:

`sudo lvmdevices --deldev {{/dev/sdXN}}`

- Добавить физический том по его PVID:

`sudo lvmdevices --addpvid {{pvid}}`

- Удалить физический том по его PVID:

`sudo lvmdevices --delpvid {{pvid}}`

- Обновить файл устройств после изменения имён устройств:

`sudo lvmdevices --update`

- Проверить файл устройств на наличие проблем:

`sudo lvmdevices --check`

- Показать версию:

`lvmdevices --version`
