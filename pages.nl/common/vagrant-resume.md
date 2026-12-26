# vagrant resume

> Hervat een door Vagrant beheerde machine die eerder was onderbroken.
> Meer informatie: <https://developer.hashicorp.com/vagrant/docs/cli/resume>.

- Hervat de machine die is opgegeven met naam of id:

`vagrant resume {{naam|id}}`

- Hervat en voer alle geconfigureerde provisioners uit:

`vagrant resume {{naam|id}} --provision`

- Hervat en geef op welke provisioners opnieuw moeten draaien:

`vagrant resume {{naam|id}} --provision-with {{provisioner}}`
