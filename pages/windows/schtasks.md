# schtasks

> Schedule commands and programs to run on the computer.
> More information: <https://learn.microsoft.com/windows-server/administration/windows-commands/schtasks>.

- List all scheduled tasks:

`schtasks /query`

- Display detailed information about a specific task:

`schtasks /query /tn {{task_name}} /v /fo list`

- Create a task that runs a program every day at a specific time:

`schtasks /create /sc daily /tn {{task_name}} /tr {{path\to\program.exe}} /st {{HH:mm}}`

- Create a task that runs a program when a user logs on:

`schtasks /create /sc onlogon /tn {{task_name}} /tr {{path\to\program.exe}}`

- Run a task immediately:

`schtasks /run /tn {{task_name}}`

- Stop a running task:

`schtasks /end /tn {{task_name}}`

- Disable or enable a task:

`schtasks /change /tn {{task_name}} {{/disable|/enable}}`

- Delete a task without asking for confirmation:

`schtasks /delete /tn {{task_name}} /f`
