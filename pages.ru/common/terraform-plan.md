# terraform plan

> Генерировать и показывать планы выполнения Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/plan>.

- Сгенерировать и показать план выполнения в текущем каталоге:

`terraform plan`

- Показать план уничтожения всех существующих удалённых объектов:

`terraform plan -destroy`

- Показать план обновления состояния Terraform и выходных значений:

`terraform plan -refresh-only`

- Указать значения для входных переменных:

`terraform plan -var '{{имя1}}={{значение1}}' -var '{{имя2}}={{значение2}}'`

- Сосредоточить внимание Terraform только на подмножестве ресурсов:

`terraform plan -target {{тип_ресурса.имя_ресурса[индекс_экземпляра]}}`

- Вывести план в виде JSON:

`terraform plan -json`

- Записать план в определённый файл:

`terraform plan -no-color >{{путь/к/файлу}}`
