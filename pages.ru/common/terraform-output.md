# terraform output

> Экспортировать структурированные данные о ресурсах Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/output>.

- Показать все выходные данные для корневого модуля:

`terraform output`

- Вывести только значение с определённым именем:

`terraform output {{имя}}`

- Преобразовать выходное значение в необработанную строку (полезно для скриптов оболочки):

`terraform output -raw`

- Отформатировать выходные данные в виде объекта JSON, с ключом на каждый вывод (полезно с jq):

`terraform output -json`
