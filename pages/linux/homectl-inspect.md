# homectl inspect

> Show details about home directories and their user accounts, including runtime state and disk usage.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Inspect the current user's account:

`homectl inspect`

- Inspect a specific user:

`homectl inspect username`

- Inspect multiple users:

`homectl inspect username1 username2`

- Display account information in formatted JSON:

`homectl inspect --json=pretty username`

- Display account information in compact JSON:

`homectl inspect --json=short username`

- Display account information in human-readable format:

`homectl inspect --json=off username`

- Display output without opening a pager:

`homectl inspect --no-pager username`

- Suppress column headers where applicable:

`homectl inspect --no-legend usename`
