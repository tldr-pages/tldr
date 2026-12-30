# vagrant provision

> Run the configured provisioners against a running Vagrant machine.
> More information: <https://developer.hashicorp.com/vagrant/docs/cli/provision>.

- Run all provisioners on the machine:

`vagrant provision`

- Run provisioners on a specific machine in a multi-machine environment:

`vagrant provision {{machine_name}}`

- Run only the provisioners with the specified names:

`vagrant provision --provision-with {{provisioner1,provisioner2}}`
