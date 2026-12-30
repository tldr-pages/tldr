# vagrant rsync

> Force synced folders of type `rsync` to sync to the guest machine.
> More information: <https://developer.hashicorp.com/vagrant/docs/cli/rsync>.

- Sync all rsync synced folders:

`vagrant rsync`

- Sync rsync synced folders of a specific machine in a multi-machine environment:

`vagrant rsync {{machine_name}}`

- Let rsync modify the ownership of the synced files:

`vagrant rsync --rsync-chown`
