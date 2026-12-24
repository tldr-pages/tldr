# vagrant ssh

> Maak via SSH verbinding met een draaiende Vagrant-machine.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/ssh>.

- Maak via SSH verbinding met de machine die in de huidige map draait:

`vagrant ssh`

- Richt je op een draaiende machine via naam of ID:

`vagrant ssh {{naam|id}}`

- Voer een SSH-commando uit en sluit af:

`vagrant ssh {{[-c|--command]}} {{ssh_commando}}`

- Maak verbinding via SSH zonder authenticatie, en laat de authenticatie aan de gebruiker over:

`vagrant ssh {{[-p|--plain]}}`
