# choco source

> Управлять источниками пакетов с помощью Chocolatey.
> Больше информации: <https://docs.chocolatey.org/en-us/choco/commands/source/>.

- Вывести список доступных источников:

`choco source list`

- Добавить новый источник пакетов:

`choco source add {{[-n|--name]}} {{имя}} {{[-s|--source]}} {{url}}`

- Добавить новый источник пакетов с учётными данными:

`choco source add {{[-n|--name]}} {{имя}} {{[-s|--source]}} {{url}} {{[-u|--user]}} {{имя_пользователя}} {{[-p|--password]}} {{пароль}}`

- Добавить новый источник пакетов с клиентским сертификатом:

`choco source add {{[-n|--name]}} {{имя}} {{[-s|--source]}} {{url}} --cert {{путь\к\файлу_сертификата}}`

- Включить источник пакетов:

`choco source enable {{[-n|--name]}} {{имя}}`

- Отключить источник пакетов:

`choco source disable {{[-n|--name]}} {{имя}}`

- Удалить источник пакетов:

`choco source remove {{[-n|--name]}} {{имя}}`
