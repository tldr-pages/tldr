# exo compute instance

> Beheer Exoscale Compute-instances.
> Meer informatie: <https://community.exoscale.com/product/compute/instances/>.

- Maak een op Debian gebaseerde Compute-instance aan met een schijfgrootte van 10 GB:

`exo compute instance create --disk-size 10 {{instance_naam}} {{[-z|--zone]}} {{zone}} --template '{{Linux Debian 12 (Bookworm) 64-bit}}'`

- Log in op een Compute-instance via SSH:

`exo compute instance ssh {{instance_naam|id}}`

- Toon alle Compute-instances:

`exo compute instance list`

- Voeg een instance toe aan een Security Group:

`exo compute instance security-group add {{instance_naam|id}} {{security_group_naam|id}}`

- Schaal de grootte van een Compute-instance:

`exo compute instance scale {{instance_naam|id}} {{instance_type}}`

- Maak een snapshot van een Compute-instance:

`exo compute instance snapshot create {{instance_naam|id}}`

- Zet een Compute-instance terug naar een snapshot (de data die na het aanmaken van de snapshot is geschreven gaat verloren):

`exo compute instance snapshot revert {{snapshot_id}} {{instance_naam|id}}`

- Vergroot de schijf van een Compute-instance naar 20 GB:

`exo compute instance resize-disk {{instance_naam|id}} 20`
