# vagrant box

> Beheer Vagrant-boxes (images van virtuele machines).
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/box>.

- Toon alle geïnstalleerde boxes:

`vagrant box list`

- Voeg een nieuwe box toe:

`vagrant box add {{hashicorp/bionic64}}`

- Voeg een box toe vanaf een aangepaste URL:

`vagrant box add {{my-box}} {{https://example.com/my-box.box}}`

- Verwijder een geïnstalleerde box:

`vagrant box remove {{hashicorp/bionic64}}`

- Werk alle boxes bij die in de huidige Vagrant-omgeving worden gebruikt:

`vagrant box update`

- Werk een specifieke box bij:

`vagrant box update --box {{bento/debian-12}}`

- Controleer of er een nieuwe versie beschikbaar is voor de box die je gebruikt:

`vagrant box outdated`

- Ruim oude versies van geïnstalleerde boxes op:

`vagrant box prune`
