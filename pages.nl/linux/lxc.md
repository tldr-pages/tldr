# lxc

> Beheer Linux-containers via de lxd REST API.
> Containernamen of patronen kunnen worden voorafgegaan door de naam van een externe server.
> Meer informatie: <https://manned.org/lxc>.

- Toon lokale containers die overeenkomen met een string. Laat de string weg om alle lokale containers te tonen:

`lxc list {{zoekstring}}`

- Toon images die overeenkomen met een string. Laat de string weg om alle images te tonen:

`lxc image list [{{remote}}:]{{zoekstring}}`

- Maak een nieuwe container aan van een image:

`lxc init [{{remote}}:]{{image}} {{container}}`

- Start een container:

`lxc start [{{remote}}:]{{container}}`

- Stop een container:

`lxc stop [{{remote}}:]{{container}}`

- Toon gedetailleerde informatie over een container:

`lxc info [{{remote}}:]{{container}}`

- Maak een snapshot van een container:

`lxc snapshot [{{remote}}:]{{container}} {{snapshot}}`

- Voer een specifiek commando uit in een container:

`lxc exec [{{remote}}:]{{container}} {{commando}}`
