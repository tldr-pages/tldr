# jira me

> Показывать настроенного пользователя `jira`.
> Больше информации: <https://github.com/ankitpokhrel/jira-cli#commands>.

- Показать настроенного пользователя `jira`:

`jira me`

- Вывести список задач, назначенных мне:

`jira issue {{[ls|list]}} {{[-a|--assignee]}} $(jira me)`

- Вывести список задач из текущего спринта, назначенных мне:

`jira sprint {{[ls|list]}} --current {{[-a|--assignee]}} $(jira me)`

- Показать справку:

`jira me {{[-h|--help]}}`
