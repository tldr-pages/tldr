# busctl list

> List peers on the D-Bus.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- List peers on the system bus:

`busctl list`

- List peers on the user bus:

`busctl --user list`

- Show only unique names:

`busctl --unique list`

- Show only well-known names:

`busctl --acquired list`

- Show only peers that can be activated but are not yet active:

`busctl --activatable list`
