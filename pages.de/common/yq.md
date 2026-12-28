# yq

> Ein leichtgewichtiger und portabler YAML-Prozessor.
> Weitere Informationen: <https://mikefarah.gitbook.io/yq/>.

- Gib eine YAML-Datei formatiert aus (v4+):

`yq eval {{pfad/zu/datei.yaml}}`

- Gib eine YAML-Datei formatiert aus (v3):

`yq read {{pfad/zu/datei.yaml}} {{[-C|--colors]}}`

- Gib das erste Element einer YAML-Datei aus, die nur ein Array enthält (v4+):

`yq eval '.[0]' {{pfad/zu/datei.yaml}}`

- Gib das erste Element einer YAML-Datei aus, die nur ein Array enthält (v3):

`yq read {{pfad/zu/datei.yaml}} '[0]'`

- Setze oder überschreibe einen Schlüssel mit einem Wert in einer Datei (v4+):

`yq eval '.{{schluessel}} = "{{wert}}"' {{[-i|--inplace]}} {{pfad/zu/datei.yaml}}`

- Setze oder überschreibe einen Schlüssel mit einem Wert in einer Datei (v3):

`yq write {{[-i|--inplace]}} {{pfad/zu/datei.yaml}} '{{schluessel}}' '{{wert}}'`

- Führe zwei Dateien zusammen und gib das Ergebnis auf `stdout` aus (v4+):

`yq eval-all 'select(filename == "{{pfad/zu/datei1.yaml}}") * select(filename == "{{pfad/zu/datei2.yaml}}")' {{pfad/zu/datei1.yaml}} {{pfad/zu/datei2.yaml}}`

- Führe zwei Dateien zusammen und gib das Ergebnis auf `stdout` aus (v3):

`yq merge {{pfad/zu/datei1.yaml}} {{pfad/zu/datei2.yaml}} {{[-C|--colors]}}`
