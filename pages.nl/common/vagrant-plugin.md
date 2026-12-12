# vagrant plugin

> Beheer Vagrant-plugins.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/plugin>.

- Toon alle momenteel geïnstalleerde plugins:

`vagrant plugin list`

- Installeer een plugin vanuit externe repositories, meestal RubyGems:

`vagrant plugin install {{vagrant_vbguest}}`

- Installeer een plugin vanuit een lokaal bestand:

`vagrant plugin install {{pad/naar/mijn_plugin.gem}}`

- Werk alle geïnstalleerde plugins bij naar hun nieuwste versie:

`vagrant plugin update`

- Werk een plugin bij naar de nieuwste versie:

`vagrant plugin update {{vagrant_vbguest}}`

- Verwijder een specifieke plugin:

`vagrant plugin uninstall {{vagrant_vbguest}}`
