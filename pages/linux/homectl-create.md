# homectl create

> Create a new home directory and user account using systemd-homed.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Create a new user account and home directory:

`sudo homectl create {{username}}`

- Create a user with a real name, in the wheel group, and 500 MiB of disk space:

`sudo homectl create {{username}} --real-name="{{Firstname Lastname}}" --member-of=wheel --disk-size=500M`

- Create a user with LUKS-encrypted storage:

`sudo homectl create {{username}} --storage=luks`

- Create a user from a JSON user record file:

`sudo homectl create --identity={{path/to/record.json}}`

- Create a user on a USB stick:

`sudo homectl create {{username}} --image-path={{/dev/disk/by-id/usb-device}}`
