# ansible-playbook

> Voer taken uit die in een playbook zijn gedefinieerd op externe machines via SSH.
> Meer informatie: <https://docs.ansible.com/projects/ansible/latest/cli/ansible-playbook.html>.

- Voer de taken in een playbook uit:

`ansible-playbook {{playbook}}`

- Voer de taken in een playbook uit met een aangepaste host-inventaris:

`ansible-playbook {{playbook}} {{[-i|--inventory]}} {{inventaris_bestand}}`

- Voer de taken in een playbook uit met extra variabelen die via de opdrachtregel zijn gedefinieerd:

`ansible-playbook {{playbook}} {{[-e|--extra-vars]}} "{{variabele1}}={{waarde1}} {{variabele2}}={{waarde2}}"`

- Voer de taken in een playbook uit met extra variabelen die in een JSON-bestand zijn gedefinieerd:

`ansible-playbook {{playbook}} {{[-e|--extra-vars]}} "@{{variabelen.json}}"`

- Voer de taken in een playbook uit voor de opgegeven tags:

`ansible-playbook {{playbook}} {{[-t|--tags]}} {{tag1,tag2}}`

- Voer de taken in een playbook uit vanaf een specifieke taak:

`ansible-playbook {{playbook}} --start-at-task {{taak_naam}}`

- Simuleer het uitvoeren van de taken in een playbook zonder wijzigingen aan te brengen:

`ansible-playbook {{playbook}} {{[-C|--check]}} {{[-D|--diff]}}`
