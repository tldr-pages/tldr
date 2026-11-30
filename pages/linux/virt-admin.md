# virt-admin

> Manage and monitor the libvirt daemon, including connected clients, server settings, logging, and daemon behaviour.
> More information: <https://libvirt.org/manpages/virt-admin.html>.

- Start the interactive administration shell:

`virt-admin`

- Connect to a specific daemon and print the version:

`virt-admin {{[-c|--connect]}} {{virtqemud:///system}} version`

- Display clients connected to a server:

`sudo virt-admin client-list {{server}}`

- Display information about a specific connected client:

`sudo virt-admin client-info {{server}} {{client_id}}`

- Instruct the daemon to exit gracefully:

`sudo virt-admin daemon-shutdown`

- Display available commands:

`virt-admin help`
