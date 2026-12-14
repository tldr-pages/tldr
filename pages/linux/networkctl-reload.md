# networkctl reload

> Reload `.netdev` and `.network` configuration files.
> Reconfigures all interfaces that matched a new, modified, or removed `.network` file.
> See also: `networkctl reconfigure`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/networkctl.html#reload>.

- Reload `.netdev` and `.network` configuration files and reconfigure matching interfaces:

`sudo networkctl reload`

- Reload configuration files from disk without reconfiguring any network interfaces (use `networkctl reconfigure` afterwards to apply changes selectively):

`sudo networkctl reload --no-reconfigure`
