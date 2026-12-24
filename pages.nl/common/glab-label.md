# glab label

> Beheer labels voor GitLab-repositories en -groepen.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/label/_index.md>.

- Toon labels van de huidige repository:

`glab label {{[ls|list]}}`

- Toon labels van een specifieke repository:

`glab label list {{[-R|--repo]}} {{eigenaar}}/{{repository}}`

- Toon labels van een specifieke groep:

`glab label list {{[-g|--group]}} {{groep_naam}}`

- Maak een nieuw label aan met een naam en kleur (naam of hexcode, standaard `#428BCA`):

`glab label create {{[-n|--name]}} {{naam}} {{[-c|--color]}} "{{kleur}}"`

- Maak een nieuw label aan met een beschrijving:

`glab label create {{[-n|--name]}} {{naam}} {{[-d|--description]}} "{{beschrijving}}"`

- Werk de naam en beschrijving van een label bij via het numerieke ID:

`glab label edit {{[-l|--label-id]}} {{label_id}} {{[-n|--new-name]}} {{nieuwe_naam}} {{[-d|--description]}} "{{beschrijving}}"`

- Verwijder een label uit de huidige repository:

`glab label delete {{naam}}`
