# vagrant port

> Toon koppelingen tussen gast- en hostpoorten.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/port>.

- Toon alle poortkoppelingen van machine(s) die in de huidige map draaien:

`vagrant port`

- Toon koppelingen voor een specifieke machine (als de `Vagrantfile` meerdere machines bevat):

`vagrant port {{machinenaam}}`

- Toon informatie over een specifieke gastpoort:

`vagrant port --guest {{poortnummer}}`

- Toon machineleesbare uitvoer:

`vagrant port --machine-readable`
