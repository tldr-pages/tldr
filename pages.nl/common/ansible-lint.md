# ansible-lint

> Pas regels toe en volg best practices met je automatiseringscontent.
> Meer informatie: <https://docs.ansible.com/projects/lint/>.

- Lint een specifiek playbook en een rolmap:

`ansible-lint {{pad/naar/playbook_bestand}} {{pad/naar/rol_map}}`

- Lint een playbook en sluit specifieke regels uit:

`ansible-lint {{[-x|--exclude-rules]}} {{regel1,regel2,...}} {{pad/naar/playbook_bestand}}`

- Lint een playbook in offlinemodus en geef de uitvoer weer in PEP8-formaat:

`ansible-lint {{[-o|--offline]}} {{[-p|--parseable]}} {{pad/naar/playbook_bestand}}`

- Lint een playbook met een aangepaste map met regels:

`ansible-lint {{[-r|--rules]}} {{pad/naar/aangepaste_regels_map}} {{pad/naar/playbook_bestand}}`

- Lint alle Ansible-content recursief in een opgegeven map:

`ansible-lint {{pad/naar/project_map}}`
