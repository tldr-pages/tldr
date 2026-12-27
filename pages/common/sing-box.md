# sing-box

> A universal proxy platform.
> More information: <https://sing-box.sagernet.org/>.

- Run the proxy service with the specified configuration file:

`sing-box run {{[-c|--config]}} {{path/to/config.json}}`

- Run the proxy service with all configuration files in a directory:

`sing-box run {{[-C|--config-directory]}} {{path/to/directory}}`

- Check a configuration file for errors:

`sing-box check {{[-c|--config]}} {{path/to/config.json}}`

- Format a configuration file and save the result to the same file:

`sing-box format {{[-w|--write]}} {{[-c|--config]}} {{path/to/config.json}}`

- Generate a random UUID:

`sing-box generate uuid`

- Generate a REALITY key pair:

`sing-box generate reality-keypair`

- Display version:

`sing-box version`
