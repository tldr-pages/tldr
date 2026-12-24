# bitsadmin

> Create, download, and monitor Background Intelligent Transfer Service (BITS) jobs.
> Note: This command is deprecated, use the PowerShell BITS cmdlets such as `Start-BitsTransfer` instead.
> More information: <https://learn.microsoft.com/windows-server/administration/windows-commands/bitsadmin>.

- Download a file and wait until the transfer is complete:

`bitsadmin /transfer {{job_name}} {{https://example.com/file.zip}} {{C}}:{{path\to\file.zip}}`

- Create a new download job:

`bitsadmin /create {{job_name}}`

- Add a file to a job:

`bitsadmin /addfile {{job_name}} {{https://example.com/file.zip}} {{C}}:{{path\to\file.zip}}`

- Start or resume a job:

`bitsadmin /resume {{job_name}}`

- Display the state of a job:

`bitsadmin /getstate {{job_name}}`

- Save the downloaded files of a job after its state is `TRANSFERRED`:

`bitsadmin /complete {{job_name}}`

- List the current user's jobs:

`bitsadmin /list`

- Cancel a job and delete its temporary files:

`bitsadmin /cancel {{job_name}}`
