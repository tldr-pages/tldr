# terraform state

> Выполнять расширенное управление состоянием в Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/state>.

- Вывести список всех ресурсов в состоянии:

`terraform state list`

- Показать атрибуты одного ресурса в состоянии:

`terraform state show {{тип_ресурса.имя_ресурса}}`

- Переместить ресурс на новый адрес:

`terraform state mv {{исходный_ресурс}} {{целевой_ресурс}}`

- Удалить ресурс из состояния без уничтожения реальной инфраструктуры:

`terraform state rm {{тип_ресурса.имя_ресурса}}`

- Получить текущее состояние и вывести его в `stdout`:

`terraform state pull`

- Загрузить локальный файл состояния в настроенный бэкенд:

`terraform state push {{путь/к/terraform.tfstate}}`
