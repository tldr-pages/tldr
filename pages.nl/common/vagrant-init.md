# vagrant init

> Initialiseer een Vagrant-omgeving in de huidige map door een `Vagrantfile` aan te maken.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/init>.

- Maak een `Vagrantfile` aan:

`vagrant init`

- Maak een `Vagrantfile` aan zonder instructieve opmerkingen:

`vagrant init {{[-m|--minimal]}}`

- Geef de boxnaam en URL op:

`vagrant init {{boxnaam}} {{box_url}}`

- Maak een `Vagrantfile` aan met een specifieke boxversie:

`vagrant init --box-version {{versie}} {{boxnaam}}`

- Stuur de `Vagrantfile` naar `stdout`:

`vagrant init {{[-o|--output]}} -`

- Overschrijf een bestaande `Vagrantfile`:

`vagrant init {{[-f|--force]}}`

- Geef een aangepast ERB-sjabloon op voor het genereren van de `Vagrantfile`:

`vagrant init --template {{pad/naar/bestand.erb}}`
