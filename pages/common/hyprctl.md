# hyprctl

> Control and query the Hyprland Wayland compositor.
> More information: <https://wiki.hyprland.org/Configuring/Using-hyprctl/>.

- List connected monitors and their modes:

`hyprctl monitors`

- List all open windows:

`hyprctl clients`

- Show information about the currently focused window:

`hyprctl activewindow`

- Dispatch a Hyprland action (e.g. close the active window):

`hyprctl dispatch {{killactive}}`

- Set a config keyword at runtime (e.g. change the gaps):

`hyprctl keyword {{general:gaps_out}} {{10}}`

- Reload the Hyprland configuration:

`hyprctl reload`

- Show the Hyprland version and build information:

`hyprctl version`
