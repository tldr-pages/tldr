# terraform test

> Выполнять интеграционные и модульные тесты для конфигураций Terraform.
> Примечание: тесты могут создать реальную инфраструктуру и повлечь расходы.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/test>.

- Запустить все тесты в текущей конфигурации:

`terraform test`

- Запустить тесты из определённого каталога:

`terraform test -test-directory {{путь/к/каталогу}}`

- Запустить только тесты в определённом тестовом файле:

`terraform test -filter {{путь/к/тестовому_файлу.tftest.hcl}}`

- Вывести результаты тестов в формате JSON:

`terraform test -json`

- Сгенерировать отчёт о тестировании в формате JUnit XML:

`terraform test -junit-xml {{путь/к/results.xml}}`

- Показать план или состояние для каждого тестового запуска:

`terraform test -verbose`
