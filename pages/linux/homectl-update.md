# homectl update

> Update a home directory and user account using systemd-homed.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/homectl.html>.

- Update the real name of a user:

`sudo homectl update {{username}} --real-name="{{Firstname Lastname}}"`

- Change the nice level of a user and set an environment variable for them:

`sudo homectl update {{username}} --nice=5 --setenv={{SOME=THING}}`

- Add a recovery key to a user account:

`sudo homectl update {{username}} --recovery-key=yes`

- Allow a FIDO2 security token to unlock a user account:

`sudo homectl update {{username}} --fido2-device=auto`

- Update the storage type for the local machine and for other machines differently:

`sudo homectl update {{username}} --match=this --storage=luks --match=other --storage=cifs`
