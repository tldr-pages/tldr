# cs resolve

> Toon de transitieve afhankelijkheden van andere afhankelijkheden.
> Meer informatie: <https://get-coursier.io/docs/cli-resolve>.

- Bepaal de lijsten met transitieve afhankelijkheden van twee afhankelijkheden:

`cs resolve {{groep_id1}}:{{artefact_id1}}:{{artefact_versie1}} {{groep_id2}}:{{artefact_id2}}:{{artefact_versie2}}`

- Bepaal de lijsten met transitieve afhankelijkheden van een pakket als afhankelijkheidsboom:

`cs resolve --tree {{groep_id}}:{{artefact_id}}:{{artefact_versie}}`

- Bepaal de afhankelijkheidsboom in omgekeerde volgorde (van een afhankelijkheid naar zijn afhankelijkheden):

`cs resolve --reverse-tree {{groep_id}}:{{artefact_id}}:{{artefact_versie}}`

- Toon alle bibliotheken die afhankelijk zijn van een specifieke bibliotheek:

`cs resolve {{groep_id}}:{{artefact_id}}:{{artefact_versie}} --what-depends-on {{gezochte_groep_id}}:{{gezocht_artefact_id}}`

- Toon alle bibliotheken die afhankelijk zijn van een specifieke bibliotheekversie:

`cs resolve {{groep_id}}:{{artefact_id}}:{{artefact_versie}} --what-depends-on {{gezochte_groep_id}}:{{gezocht_artefact_id}}{{gezochte_artefact_versie}}`

- Toon eventuele conflicten tussen een reeks pakketten:

`cs resolve --conflicts {{groep_id1:artefact_id1:artefact_versie1 groep_id2:artefact_id2:artefact_versie2 ...}}`
