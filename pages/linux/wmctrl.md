# wmctrl

> CLI for X Window Manager.
> More information: <https://manned.org/wmctrl>.

- [l]ist all windows, managed by the window manager:

`wmctrl -l`

- List all virtual [d]esktops (workspaces), marking the current one with an asterisk:

`wmctrl -d`

- Switch to the first window whose (partial) title matches:

`wmctrl -a {{window_title}}`

- Move a window to the current workspace, [R]aise it, and give it focus:

`wmctrl -R {{window_title}}`

- [s]witch to a workspace:

`wmctrl -s {{workspace_number}}`

- Select a window and toggle fullscreen:

`wmctrl -r {{window_title}} -b toggle,fullscreen`

- Select a window and move it to a workspace:

`wmctrl -r {{window_title}} -t {{workspace_number}}`

- [c]lose a window gracefully:

`wmctrl -c {{window_title}}`
