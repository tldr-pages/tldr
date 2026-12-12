# ansible-inventory

> Toon of dump een Ansible-inventaris.
> Zie ook: `ansible`.
> Meer informatie: <https://docs.ansible.com/projects/ansible/latest/cli/ansible-inventory.html>.

- Toon de standaardinventaris:

`ansible-inventory --list`

- Toon een aangepaste inventaris:

`ansible-inventory --list {{[-i|--inventory-file]}} {{pad/naar/bestand_of_script_of_map}}`

- Toon de standaardinventaris in YAML:

`ansible-inventory --list {{[-y|--yaml]}}`

- Dump de standaardinventaris naar een bestand:

`ansible-inventory --list --output {{pad/naar/bestand}}`
