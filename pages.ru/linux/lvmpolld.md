# lvmpolld

> Демон опроса LVM, контролирующий длительные операции LVM.
> Больше информации: <https://manned.org/lvmpolld>.

- Запустить демон на переднем плане:

`lvmpolld {{[-f|--foreground]}}`

- Запустить на переднем плане с отладочным журналированием:

`lvmpolld {{[-f|--foreground]}} {{[-l|--log]}} debug`

- Задать таймаут завершения по бездействию (в секундах):

`lvmpolld {{[-t|--timeout]}} {{300}}`

- Использовать пользовательский путь к сокету:

`lvmpolld {{[-s|--socket]}} {{/tmp/lvmpolld.socket}}`

- Использовать пользовательский PID-файл:

`lvmpolld {{[-p|--pidfile]}} {{/tmp/lvmpolld.pid}}`

- Показать текущее состояние:

`lvmpolld --dump`
