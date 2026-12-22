# busctl list

> List peers on the D-Bus bus by their service names.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Show all peers on the system bus:

`busctl list`

- Show peers on the user bus:

`busctl list --user`

- Show only unique bus names (skip well-known names):

`busctl list --unique`

- Show only activatable services:

`busctl list --activatable`

- Include acquired, activatable, and unique names in the output:

`busctl list --acquired --activatable --unique`

- Output the list in JSON format:

`busctl list --json={{short|pretty|off}}`

- Print output without a pager:

`busctl list --no-pager`
