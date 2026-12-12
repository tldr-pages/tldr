# vagrant

> Beheer lichtgewicht, reproduceerbare en draagbare ontwikkelomgevingen.
> Sommige subcommando's zoals `box`, `snapshot`, `halt`, enz. hebben hun eigen documentatie.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli>.

- Maak een `Vagrantfile` aan in de huidige map met de standaard Vagrant-box:

`vagrant init`

- Maak een `Vagrantfile` aan met een box uit het Vagrant Public Registry:

`vagrant init {{ubuntu/focal64}}`

- Start en provisioneer de Vagrant-omgeving:

`vagrant up`

- Onderbreek de machine:

`vagrant suspend`

- Stop de machine:

`vagrant halt`

- Maak via SSH verbinding met de machine:

`vagrant ssh`

- Toon het SSH-configuratiebestand van de draaiende Vagrant-machine:

`vagrant ssh-config`

- Toon alle lokale boxes:

`vagrant box list`
