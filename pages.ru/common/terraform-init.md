# terraform init

> Инициализировать новый или существующий рабочий каталог Terraform.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/init>.

- Инициализировать текущий рабочий каталог:

`terraform init`

- Инициализировать и обновить модули и провайдеры до последних допустимых версий:

`terraform init -upgrade`

- Инициализировать и переконфигурировать бэкенд, игнорируя сохранённую конфигурацию:

`terraform init -reconfigure`

- Инициализировать и переконфигурировать бэкенд, пытаясь мигрировать существующее состояние:

`terraform init -migrate-state`

- Инициализировать с дополнительной конфигурацией бэкенда:

`terraform init -backend-config '{{ключ}}={{значение}}'`

- Инициализировать без инициализации бэкенда или HCP Terraform:

`terraform init -backend=false`

- Инициализировать без интерактивных запросов (полезно для автоматизации):

`terraform init -input=false`

- Инициализировать с режимом файла блокировки зависимостей, установленным в readonly:

`terraform init -lockfile readonly`
