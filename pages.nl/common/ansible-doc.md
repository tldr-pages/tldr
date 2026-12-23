# ansible-doc

> Toon informatie over modules die in Ansible-bibliotheken zijn geïnstalleerd.
> Toon een beknopte lijst van plug-ins en hun korte beschrijvingen.
> Meer informatie: <https://docs.ansible.com/projects/ansible/latest/cli/ansible-doc.html>.

- Toon beschikbare actie-plug-ins (modules):

`ansible-doc {{[-l|--list]}}`

- Toon beschikbare plug-ins van een specifiek type:

`ansible-doc {{[-t|--type]}} {{become|cache|callback|cliconf|connection|...}} {{[-l|--list]}}`

- Toon informatie over een specifieke actie-plug-in (module):

`ansible-doc {{plug-in_naam}}`

- Toon informatie over een plug-in van een specifiek type:

`ansible-doc {{[-t|--type]}} {{become|cache|callback|cliconf|connection|...}} {{plug-in_naam}}`

- Toon het playbook-fragment voor een actie-plug-in (module):

`ansible-doc {{[-s|--snippet]}} {{plug-in_naam}}`

- Toon informatie over een actie-plug-in (module) als JSON:

`ansible-doc {{[-j|--json]}} {{plug-in_naam}}`
