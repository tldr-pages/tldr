# homectl passwd

> Change the password of a home directory and user account.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Change the password of a specific user:

`sudo homectl passwd {{username}}`

- Change the password of a user on a remote host:

`sudo homectl passwd {{username}} --host {{user@hostname}}`

- Change the password of a user in a local container:

`sudo homectl passwd {{username}} --machine {{container}}`

- Change the password of a user without being asked to authenticate for the privileged operation:

`sudo homectl passwd {{username}} --no-ask-password`
