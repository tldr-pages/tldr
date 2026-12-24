# ansible-galaxy

> Voer verschillende bewerkingen uit op Ansible-rollen en -collecties.
> Meer informatie: <https://docs.ansible.com/projects/ansible/latest/cli/ansible-galaxy.html>.

- Toon geïnstalleerde rollen of collecties:

`ansible-galaxy {{role|collection}} list`

- Zoek naar een rol met verschillende niveaus van uitgebreidheid (`-v` moet aan het einde worden opgegeven):

`ansible-galaxy role search {{zoekwoord}} -v{{vvvvv}}`

- Installeer of verwijder rol(len):

`ansible-galaxy role {{install|remove}} {{rol_naam1 rol_naam2 ...}}`

- Maak een nieuwe rol aan:

`ansible-galaxy role init {{rol_naam}}`

- Toon informatie over een rol:

`ansible-galaxy role info {{rol_naam}}`

- Installeer of verwijder collectie(s):

`ansible-galaxy collection {{install|remove}} {{collectie_naam1 collectie_naam2 ...}}`

- Toon de help over rollen of collecties:

`ansible-galaxy {{role|collection}} {{[-h|--help]}}`
