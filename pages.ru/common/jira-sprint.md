# jira sprint

> Управлять спринтами в доске проекта Jira.
> Больше информации: <https://github.com/ankitpokhrel/jira-cli#sprint>.

- Вывести список спринтов и их задач в представлении обозревателя:

`jira sprint {{[ls|list]}}`

- Вывести список задач из текущего спринта:

`jira sprint {{[ls|list]}} --current`

- Вывести список задач из текущего спринта, назначенных мне:

`jira sprint {{[ls|list]}} --current {{[-a|--assignee]}} $(jira me)`

- Вывести список задач с высоким приоритетом из текущего спринта, назначенных мне:

`jira sprint {{[ls|list]}} --current {{[-a|--assignee]}} $(jira me) {{[-y|--priority]}} High`

- Добавить задачи в спринт с помощью интерактивного запроса:

`jira sprint add`
