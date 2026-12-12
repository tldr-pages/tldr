# vagrant reload

> Equivalent van het uitvoeren van `halt` gevolgd door `up`.
> Een reload is meestal nodig om wijzigingen in een Vagrantfile van kracht te laten worden.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/reload>.

- Laad de momenteel draaiende machine opnieuw:

`vagrant reload`

- Richt je op een machine via naam of ID:

`vagrant reload {{naam|id}}`

- Forceer het uitvoeren van de provisioners:

`vagrant reload --provision`
