# lxc profile

> Beheer profielen voor LXD-containers.
> Meer informatie: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/profile/>.

- Toon alle beschikbare profielen:

`lxc profile list`

- Toon de configuratie van een specifiek profiel:

`lxc profile show {{profiel_naam}}`

- Bewerk een specifiek profiel in de standaardeditor:

`lxc profile edit {{profiel_naam}}`

- Bewerk een specifiek profiel en importeer de configuratiewaarden uit een bestand:

`lxc <{{config.yaml}} profile edit {{profiel_naam}}`

- Start een nieuwe container met specifieke profielen:

`lxc launch {{container_image}} {{container_naam}} {{[-p|--profile]}} {{profiel1}} {{[-p|--profile]}} {{profiel2}}`

- Wijzig de profielen van een draaiende container:

`lxc profile assign {{container_naam}} {{profiel1,profiel2}}`
