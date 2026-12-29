# vagrant package

> Package a running Vagrant environment into a reusable box.
> More information: <https://developer.hashicorp.com/vagrant/docs/cli/package>.

- Package the current Vagrant environment into `package.box`:

`vagrant package`

- Package a specific Vagrant machine by name or ID:

`vagrant package {{name|id}}`

- Save the resulting package to a custom output file:

`vagrant package --output {{path/to/custom.box}}`

- Package a VirtualBox machine managed directly by VirtualBox:

`vagrant package --base {{vm_name|uuid}}`

- Include additional files in the packaged box:

`vagrant package --include {{path/to/file1,path/to/file2,...}}`

- Package a custom `Vagrantfile` with the box:

`vagrant package --vagrantfile {{path/to/Vagrantfile}}`
