# az sshkey

> Beheer openbare SSH-sleutels met virtuele machines.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/sshkey>.

- Maak een nieuwe SSH-sleutel aan:

`az sshkey create --name {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`

- Upload een bestaande SSH-sleutel:

`az sshkey create --name {{naam}} {{[-g|--resource-group]}} {{resourcegroep}} --public-key "{{@pad/naar/key.pub}}"`

- Toon alle openbare SSH-sleutels:

`az sshkey list`

- Toon informatie over een openbare SSH-sleutel:

`az sshkey show --name {{naam}} {{[-g|--resource-group]}} {{resourcegroep}}`
