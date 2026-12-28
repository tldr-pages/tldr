# vagrant up

> Create, configure, and start the guest machines defined in a `Vagrantfile`.
> See also: `vagrant halt`, `vagrant reload`, `vagrant destroy`.
> More information: <https://developer.hashicorp.com/vagrant/docs/cli/up>.

- Start all machines defined in the `Vagrantfile` in the current directory:

`vagrant up`

- Start a specific machine by its name, or by its ID from `vagrant global-status`:

`vagrant up {{name|id}}`

- Start the machine using a specific provider:

`vagrant up --provider {{virtualbox|vmware_desktop|hyperv|docker|...}}`

- Start the machine and force the provisioners to run:

`vagrant up --provision`

- Start the machine without running any provisioners:

`vagrant up --no-provision`

- Start the machine and run only specific provisioners:

`vagrant up --provision-with {{provisioner1,provisioner2,...}}`

- Keep the machine instead of destroying it if the first boot fails (useful for debugging):

`vagrant up --no-destroy-on-error`

- Start machines one at a time instead of in parallel:

`vagrant up --no-parallel`
