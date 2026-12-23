# dvc dag

> Visualiseer de pipeline(s) die in `dvc.yaml` zijn gedefinieerd.
> Meer informatie: <https://doc.dvc.org/command-reference/dag>.

- Visualiseer de volledige pipeline:

`dvc dag`

- Visualiseer de pipeline-stages tot en met een opgegeven doelstage:

`dvc dag {{doel}}`

- Exporteer de pipeline in het dot-formaat:

`dvc dag --dot >{{pad/naar/pipeline.dot}}`
