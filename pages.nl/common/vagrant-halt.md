# vagrant halt

> Sluit de draaiende machine af die Vagrant beheert.
> Zie ook: `vagrant box`, `vagrant plugin`, `vagrant validate`.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/halt>.

- Stop de momenteel draaiende Vagrant-machine netjes:

`vagrant halt`

- Stop een specifieke machine via zijn ID of naam netjes:

`vagrant halt {{id_of_naam}}`

- Forceer het stoppen van de huidige draaiende machine(s) (dit kan meerdere draaiende machines treffen als ze deel uitmaken van dezelfde Vagrant-omgeving):

`vagrant halt {{[-f|--force]}}`

- Forceer het stoppen van een specifieke machine via zijn ID of naam:

`vagrant halt {{[-f|--force]}} {{id_of_naam}}`
