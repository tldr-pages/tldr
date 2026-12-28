# choco push

> Отправлять скомпилированный пакет NuGet (`.nupkg`) в фид пакетов.
> Больше информации: <https://docs.chocolatey.org/en-us/create/commands/push/>.

- Отправить скомпилированный `.nupkg` в указанный фид:

`choco push {{[-s|--source]}} {{https://push.chocolatey.org/}}`

- Отправить скомпилированный `.nupkg` в указанный фид с тайм-аутом в секундах (по умолчанию — 2700):

`choco push {{[-s|--source]}} {{https://push.chocolatey.org/}} {{[--timeout|--execution-timeout]}} {{500}}`
