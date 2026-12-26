# terraform validate

> Проверять файлы конфигурации в каталоге.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/validate>.

- Проверить конфигурацию в текущем каталоге:

`terraform validate`

- Вывести результат проверки в формате JSON:

`terraform validate -json`

- Проверить конфигурацию без проверки тестовых файлов:

`terraform validate -no-tests`

- Проверить конфигурацию в определённом каталоге:

`terraform validate {{путь/к/каталогу}}`

- Проверить конфигурацию, используя пользовательский тестовый каталог:

`terraform validate -test-directory {{путь/к/тестовому_каталогу}}`
