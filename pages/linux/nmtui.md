# nmtui

> Text user interface for controlling NetworkManager.
> Use `<ArrowKeys>` to navigate, `<Enter>` to select an option.
> See also: `nmcli`.
> More information: <https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmtui.html>.

- Open the user interface:

`nmtui`

- List available connections, with the option to activate or deactivate them:

`nmtui connect`

- Connect to a given network:

`nmtui connect {{name|uuid|device|ssid}}`

- Add, edit, or delete connections:

`nmtui edit`

- Edit a given connection:

`nmtui edit {{name|id}}`

- Set the system hostname:

`nmtui hostname`
