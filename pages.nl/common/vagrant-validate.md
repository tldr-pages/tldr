# vagrant validate

> Controleer de geldigheid van een Vagrantfile.
> Zie ook: `vagrant box`, `vagrant plugin`.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/validate>.

- Valideer de syntaxis van de Vagrantfile om te controleren of deze correct is opgebouwd en foutloos is:

`vagrant validate`

- Controleer of de Vagrantfile correct is opgebouwd en negeer providerspecifieke configuratie-opties:

`vagrant validate {{[-p|--ignore-provider]}} {{docker|hypervlibvirt|parallels|qemu|virtualbox|vmware_desktop}}`
