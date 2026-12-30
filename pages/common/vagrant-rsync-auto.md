# vagrant rsync-auto

> Automatically sync rsync synced folders when files change.
> More information: <https://developer.hashicorp.com/vagrant/docs/cli/rsync-auto>.

- Watch all rsync synced folders and sync changes:

`vagrant rsync-auto`

- Watch a specific machine in a multi-machine environment:

`vagrant rsync-auto {{machine_name}}`

- Force polling of the filesystem instead of using native events:

`vagrant rsync-auto --poll`

- Let rsync modify the ownership of the synced files:

`vagrant rsync-auto --rsync-chown`
