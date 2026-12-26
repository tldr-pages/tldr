# vagrant destroy

> Stop een gastmachine en vernietig al zijn resources.
> Geïnstalleerde boxes blijven ongewijzigd.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/destroy>.

- Vernietig de momenteel draaiende machine:

`vagrant destroy`

- Richt je op een machine via naam of ID:

`vagrant destroy {{naam|id}}`

- Vraag niet om bevestiging voordat er wordt vernietigd:

`vagrant destroy {{[-f|--force]}}`

- Sluit de machine netjes af:

`vagrant destroy {{[-g|--graceful]}}`
