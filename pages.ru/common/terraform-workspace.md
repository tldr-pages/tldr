# terraform workspace

> Управлять рабочими пространствами Terraform для нескольких окружений.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/workspace>.

- Вывести список всех рабочих пространств:

`terraform workspace list`

- Показать имя текущего рабочего пространства:

`terraform workspace show`

- Создать новое рабочее пространство:

`terraform workspace new {{имя_рабочего_пространства}}`

- Выбрать существующее рабочее пространство:

`terraform workspace select {{имя_рабочего_пространства}}`

- Выбрать рабочее пространство, создав его, если оно не существует:

`terraform workspace select -or-create {{имя_рабочего_пространства}}`

- Удалить рабочее пространство:

`terraform workspace delete {{имя_рабочего_пространства}}`

- Удалить рабочее пространство, даже если оно отслеживает ресурсы:

`terraform workspace delete -force {{имя_рабочего_пространства}}`
