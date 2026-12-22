# lxc exec

> Voer commando's uit in LXD-instanties.
> Het commando wordt direct zonder shell uitgevoerd, dus variabelen en omleidingen worden niet geïnterpreteerd.
> Meer informatie: <https://canonical.com/lxd/docs/latest/reference/manpages/lxc/exec/>.

- Voer een commando uit in een instantie:

`lxc exec {{instantie_naam}} -- {{commando}}`

- Voer meerdere commando's uit in een shell binnen een instantie:

`lxc exec {{instantie_naam}} -- sh -c "{{commando1 && commando2}}"`

- Open een interactieve shell in een instantie:

`lxc exec {{instantie_naam}} -- bash`

- Voer een commando uit met een ingestelde omgevingsvariabele:

`lxc exec {{instantie_naam}} --env {{naam}}={{waarde}} -- {{commando}}`

- Voer een commando uit als een specifieke gebruiker:

`lxc exec {{instantie_naam}} --user {{gebruiker_id}} -- {{commando}}`
