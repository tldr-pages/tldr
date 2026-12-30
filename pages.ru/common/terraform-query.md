# terraform query

> Запрашивать удалённую инфраструктуру о ресурсах, соответствующих критериям в файлах `.tfquery.hcl`.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/query>.

- Запросить инфраструктуру, используя файлы `.tfquery.hcl` в текущем каталоге:

`terraform query`

- Запросить и сгенерировать блоки импорта и конфигурацию ресурсов:

`terraform query -generate-config-out {{путь/к/generated.tf}}`

- Указать значения для входных переменных, определённых в файле запроса:

`terraform query -var '{{имя1}}={{значение1}}' -var '{{имя2}}={{значение2}}'`

- Указать значения для входных переменных из файла:

`terraform query -var-file {{путь/к/файлу.tfvars}}`

- Вывести результаты в формате JSON:

`terraform query -json`
