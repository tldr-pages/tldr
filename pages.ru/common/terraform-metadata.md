# terraform metadata

> Показывать метаданные о Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/internals/functions-meta>.

- Вывести сигнатуры и описания всех доступных функций в формате JSON:

`terraform metadata functions -json`

- Вывести список имён всех доступных функций:

`terraform metadata functions -json | jq '.function_signatures | keys'`

- Показать сигнатуру и описание определённой функции:

`terraform metadata functions -json | jq '.function_signatures.{{имя_функции}}'`
