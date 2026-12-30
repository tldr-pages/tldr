# terraform providers

> Управлять зависимостями провайдеров для конфигураций Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/providers>.

- Показать провайдеров, требуемых конфигурацией:

`terraform providers`

- Обновить файл блокировки зависимостей для всех провайдеров:

`terraform providers lock`

- Обновить файл блокировки для нескольких целевых платформ:

`terraform providers lock -platform={{linux_amd64}} -platform={{darwin_arm64}}`

- Создать зеркало всех требуемых провайдеров в локальном каталоге:

`terraform providers mirror {{путь/к/каталогу_зеркала}}`

- Создать зеркало провайдеров для определённой платформы:

`terraform providers mirror -platform={{linux_amd64}} {{путь/к/каталогу_зеркала}}`

- Вывести схемы провайдеров в формате JSON:

`terraform providers schema -json`

- Сгенерировать записи файла блокировки, используя зеркало файловой системы:

`terraform providers lock -fs-mirror={{путь/к/зеркалу}}`

- Сгенерировать записи файла блокировки, используя сетевое зеркало:

`terraform providers lock -net-mirror={{https://mirror.example.com/providers/}}`
