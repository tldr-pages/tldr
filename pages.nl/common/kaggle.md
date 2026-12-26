# kaggle

> Officiële CLI voor Kaggle, geïmplementeerd in Python 3.
> Meer informatie: <https://github.com/Kaggle/kaggle-api/blob/main/docs/README.md>.

- Toon de huidige configuratiewaarden:

`kaggle config view`

- Download een specifiek bestand uit een competitiedataset:

`kaggle {{[c|competitions]}} download {{competitie}} {{[-f|--file]}} {{pad/naar/bestand}}`

- Toon competities die overeenkomen met een zoekterm:

`kaggle {{[c|competitions]}} list {{[-s|--search]}} {{zoekterm}}`

- Toon de beschikbare bestanden van een specifieke competitie:

`kaggle {{[c|competitions]}} files {{competitie}}`

- Dien een bestand met een bericht in bij een competitie:

`kaggle {{[c|competitions]}} submit {{competitie}} {{[-f|--file]}} {{pad/naar/inzending.csv}} {{[-m|--message]}} "{{bericht}}"`

- Toon datasets die overeenkomen met een zoekterm:

`kaggle {{[d|datasets]}} list {{[-s|--search]}} {{zoekterm}}`

- Download alle bestanden van een dataset:

`kaggle {{[d|datasets]}} download {{eigenaar}}/{{dataset_naam}}`

- Toon kernels (notebooks) die overeenkomen met een zoekterm:

`kaggle {{[k|kernels]}} list {{[-s|--search]}} {{zoekterm}}`
