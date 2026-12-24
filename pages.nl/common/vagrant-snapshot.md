# vagrant snapshot

> Beheer snapshots van Vagrant-machines.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/snapshot>.

- Maak een snapshot van de machine (draaiend of gestopt):

`vagrant snapshot save {{snapshotnaam}}`

- Herstel een snapshot en start de machine:

`vagrant snapshot restore {{snapshotnaam}}`

- Herstel een snapshot zonder de machine te starten:

`vagrant snapshot restore --no-start {{snapshotnaam}}`

- Verwijder een snapshot:

`vagrant snapshot delete {{snapshotnaam}}`

- Toon beschikbare snapshots van de machine:

`vagrant snapshot list`
