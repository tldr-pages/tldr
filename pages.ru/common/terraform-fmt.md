# terraform fmt

> Форматировать конфигурацию в соответствии с соглашениями о стиле языка Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/fmt>.

- Отформатировать конфигурацию в текущем каталоге:

`terraform fmt`

- Отформатировать конфигурацию в текущем каталоге и подкаталогах:

`terraform fmt -recursive`

- Показать различия изменений форматирования:

`terraform fmt -diff`

- Не выводить список файлов, которые были отформатированы, в `stdout`:

`terraform fmt -list=false`
