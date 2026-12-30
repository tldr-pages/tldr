# terraform force-unlock

> Вручную снимать застрявшую блокировку состояния Terraform без изменения инфраструктуры.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/force-unlock>.

- Разблокировать состояние, используя идентификатор блокировки из сообщения об ошибке блокировки:

`terraform force-unlock {{идентификатор_блокировки}}`

- Разблокировать состояние без запроса подтверждения:

`terraform force-unlock -force {{идентификатор_блокировки}}`
