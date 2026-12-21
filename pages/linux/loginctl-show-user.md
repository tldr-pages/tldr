# loginctl show-user

> Show properties of a user account, such as its sessions, linger state, and resource limits.
> See also: `loginctl user-status`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>.

- Show all properties of a specific user:

`loginctl show-user {{username}}`

- Show only a specific property of a user:

`loginctl show-user {{username}} --property {{Linger}}`

- Show only the value of a specific property:

`loginctl show-user {{username}} --property {{Linger}} --value`
