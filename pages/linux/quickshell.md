# quickshell

> Toolkit for building desktop shells in QML: components of a desktop such as bars, widgets, lock screens, and display managers.
> More information: <https://quickshell.org/docs/guide/>.

- Start the default Quickshell configuration:

`quickshell`

- Start a configuration by its name:

`quickshell {{[-c|--config]}} {{config_name}}`

- Start a configuration in the background by its name:

`quickshell {{[-d|--daemonize]}} {{[-c|--config]}} {{config_name}}`

- List all running Quickshell instances:

`quickshell list {{[-a|--all]}}`

- Call a function in a running configuration:

`quickshell ipc {{[-c|--config]}} {{config_name}} call {{target}} {{function}}`

- Stop a running configuration:

`quickshell kill {{[-c|--config]}} {{config_name}}`
