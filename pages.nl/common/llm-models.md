# llm models

> Beheer de modellen die beschikbaar zijn voor het commando `llm`.
> Meer informatie: <https://llm.datasette.io/en/stable/help.html#llm-models-help>.

- Toon alle beschikbare modellen:

`llm models list`

- Toon modellen die overeenkomen met een zoekopdracht ([q]uery):

`llm models list {{[-q|--query]}} {{gpt}}`

- Toon modellen die tools ondersteunen:

`llm models list --tools`

- Toon modellen samen met hun ondersteunde opties:

`llm models list --options`

- Toon het huidige standaardmodel:

`llm models default`

- Stel het standaardmodel in:

`llm models default {{model_id_of_alias}}`
