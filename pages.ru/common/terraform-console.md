# terraform console

> Запускать интерактивную консоль для вычисления выражений Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/console>.

- Запустить интерактивную консоль для вычисления выражений:

`terraform console`

- Вычислить выражения относительно планируемого состояния вместо текущего:

`terraform console -plan`

- Вычислить определённое выражение неинтерактивно:

`echo "{{выражение}}" | terraform console`

- Указать значения для входных переменных:

`terraform console -var '{{имя1}}={{значение1}}' -var '{{имя2}}={{значение2}}'`

- Указать значения для входных переменных из файла:

`terraform console -var-file {{путь/к/файлу.tfvars}}`
