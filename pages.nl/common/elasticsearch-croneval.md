# elasticsearch-croneval

> Valideer en evalueer een `cron`-expressie. Dit commando helpt te controleren of `cron`-expressies geldig zijn voor gebruik met Elasticsearch en de verwachte resultaten opleveren.
> Meer informatie: <https://www.elastic.co/docs/reference/elasticsearch/command-line-tools/elasticsearch-croneval>.

- Evalueer een `cron`-expressie en toon de volgende 10 uitvoertijdstippen (standaardgedrag):

`elasticsearch-croneval "{{cron_expressie}}"`

- Evalueer een `cron`-expressie en toon een specifiek aantal toekomstige uitvoertijdstippen:

`elasticsearch-croneval "{{cron_expressie}}" {{[-c|--count]}} {{geheel_getal}}`

- Toon gedetailleerde informatie (inclusief stacktrace) voor een ongeldige `cron`-expressie:

`elasticsearch-croneval "{{ongeldige_cron_expressie}}" {{[-d|--detail]}}`

- Toon minimale uitvoer (stille modus):

`elasticsearch-croneval "{{cron_expressie}}" {{[-s|--silent]}}`

- Toon uitgebreide uitvoer:

`elasticsearch-croneval "{{cron_expressie}}" {{[-v|--verbose]}}`
