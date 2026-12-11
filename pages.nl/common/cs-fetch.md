# cs fetch

> Haal de JAR-bestanden van afhankelijkheden op.
> Meer informatie: <https://get-coursier.io/docs/cli-fetch>.

- Haal een specifieke versie van een `.jar` op:

`cs fetch {{groep_id}}:{{artefact_id}}:{{artefact_versie}}`

- Haal een pakket op en bepaal het classpath dat bij het geselecteerde pakket hoort in een omgevingsvariabele:

`CP="$(cs fetch --classpath org.scalameta::scalafmt-cli:latest.release)"`

- Haal de broncode van een specifieke `.jar` op:

`cs fetch --sources {{groep_id}}:{{artefact_id}}:{{artefact_versie}}`

- Haal de javadoc-jars op:

`cs fetch --javadoc {{groep_id}}:{{artefact_id}}:{{artefact_versie}}`

- Haal een afhankelijkheid op met javadoc-jars en bron-jars:

`cs fetch --default={{true}} --sources --javadoc {{groep_id}}:{{artefact_id}}:{{artefact_versie}}`

- Haal jars op die uit afhankelijkheidsbestanden komen:

`cs fetch {{--dependency-file pad/naar/bestand1 --dependency-file pad/naar/bestand2 ...}}`
