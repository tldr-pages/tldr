# lxc delete

> Delete LXD instances and snapshots.
> More information: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/delete/>.

- Delete a stopped instance:

`lxc delete {{instance_name}}`

- Delete multiple stopped instances:

`lxc delete {{instance_name1 instance_name2 ...}}`

- Delete an instance, stopping it first if it is running:

`lxc delete {{[-f|--force]}} {{instance_name}}`

- Delete an instance after asking for confirmation:

`lxc delete {{[-i|--interactive]}} {{instance_name}}`

- Delete a snapshot of an instance:

`lxc delete {{instance_name}}/{{snapshot_name}}`
