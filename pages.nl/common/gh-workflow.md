# gh workflow

> Toon, bekijk en voer GitHub Actions-workflows uit.
> Meer informatie: <https://cli.github.com/manual/gh_workflow>.

- Selecteer interactief een workflow om de laatste jobs van te bekijken:

`gh workflow view`

- Bekijk een specifieke workflow in de standaardbrowser:

`gh workflow view {{id|workflow_naam|bestandsnaam.yml}} {{[-w|--web]}}`

- Toon de YAML-definitie van een specifieke workflow:

`gh workflow view {{id|workflow_naam|bestandsnaam.yml}} {{[-y|--yaml]}}`

- Toon de YAML-definitie voor een specifieke Git-branch of -tag:

`gh workflow view {{id|workflow_naam|bestandsnaam.yml}} {{[-r|--ref]}} {{branch|tag_naam}} {{[-y|--yaml]}}`

- Toon workflowbestanden (gebruik `--all` om uitgeschakelde workflows mee te nemen):

`gh workflow {{[ls|list]}}`

- Voer een handmatige workflow uit met parameters:

`gh workflow run {{id|workflow_naam|bestandsnaam.yml}} {{--raw-field param1=value1 --raw-field param2=value2 ...}}`

- Voer een handmatige workflow uit met een specifieke branch of tag en JSON-parameters van `stdin`:

`echo '{{{"param1": "value1", "param2": "value2", ...}}}' | gh workflow run {{id|workflow_naam|bestandsnaam.yml}} {{[-r|--ref]}} {{branch|tag_naam}}`

- Schakel een specifieke workflow in of uit:

`gh workflow {{enable|disable}} {{id|workflow_naam|bestandsnaam.yml}}`
