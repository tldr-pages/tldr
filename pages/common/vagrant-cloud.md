# vagrant cloud

> Manage Vagrant boxes, versions, providers, and authentication on Vagrant Cloud.
> More information: <https://developer.hashicorp.com/vagrant/docs/cli>.

- Log in to Vagrant Cloud:

`vagrant cloud auth login`

- Display the currently authenticated user:

`vagrant cloud auth whoami`

- Search Vagrant Cloud for boxes matching a query:

`vagrant cloud search {{query}}`

- Publish a box version from a provider file and release it:

`vagrant cloud publish {{organization/box_name}} {{version}} {{provider_name}} {{path/to/box.box}} --release`

- Log out of Vagrant Cloud:

`vagrant cloud auth logout`
