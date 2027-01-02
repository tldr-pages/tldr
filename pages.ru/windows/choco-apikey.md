# choco apikey

> Управлять API-ключами для источников Chocolatey.
> Больше информации: <https://docs.chocolatey.org/en-us/create/commands/api-key/>.

- Показать список источников и их API-ключей:

`choco apikey`

- Показать определённый источник и его API-ключ:

`choco apikey {{[-s|--source]}} "{{url_источника}}"`

- Задать API-ключ для источника:

`choco apikey {{[-s|--source]}} "{{url_источника}}" {{[-k|--api-key]}} "{{API_ключ}}"`

- Удалить API-ключ для источника:

`choco apikey remove {{[-s|--source]}} "{{url_источника}}"`
