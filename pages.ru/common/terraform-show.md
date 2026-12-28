# terraform show

> Читать и выводить файл состояния или плана Terraform в человекочитаемой форме.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/show>.

- Показать текущее состояние:

`terraform show`

- Показать определённый файл состояния:

`terraform show {{путь/к/terraform.tfstate}}`

- Показать определённый файл плана:

`terraform show {{путь/к/файлу.tfplan}}`

- Вывести в формате JSON:

`terraform show -json`

- Вывести файл плана в формате JSON:

`terraform show -json {{путь/к/файлу.tfplan}}`

- Записать в файл без цветовых кодов:

`terraform show -no-color >{{путь/к/файлу}}`
