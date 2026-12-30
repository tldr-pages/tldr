# terraform modules

> Выводить список модулей, объявленных в конфигурации Terraform, и их разрешённые версии.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/modules>.

- Вывести список всех модулей, объявленных в текущей конфигурации:

`terraform modules`

- Вывести модули в формате JSON:

`terraform modules -json`

- Указать значения для входных переменных корневого модуля:

`terraform modules -var '{{имя1}}={{значение1}}' -var '{{имя2}}={{значение2}}'`

- Указать значения для входных переменных из файла:

`terraform modules -var-file {{путь/к/файлу.tfvars}}`
