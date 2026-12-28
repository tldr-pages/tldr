# terraform graph

> Генерировать визуальное представление конфигурации или плана выполнения.
> Вывод в формате DOT и может быть визуализирован с помощью GraphViz.
> Больше информации: <https://developer.hashicorp.com/terraform/cli/commands/graph>.

- Сгенерировать граф зависимостей для текущей конфигурации:

`terraform graph`

- Сгенерировать граф и визуализировать его в файл PNG с помощью GraphViz:

`terraform graph | dot -Tpng >{{путь/к/графу.png}}`

- Сгенерировать граф из сохранённого файла плана:

`terraform graph -plan={{путь/к/tfplan}}`

- Сгенерировать граф, выделяя циклы зависимостей:

`terraform graph -draw-cycles`

- Сгенерировать граф определённого типа (plan, apply и др.):

`terraform graph -type={{plan|plan-refresh-only|plan-destroy|apply}}`
