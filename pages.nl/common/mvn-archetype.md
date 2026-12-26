# mvn archetype

> Genereer een nieuw Maven-project vanuit een vooraf gedefinieerd sjabloon (archetype).
> Meer informatie: <https://maven.apache.org/archetype/maven-archetype-plugin/usage.html>.

- Genereer interactief een nieuw project:

`mvn archetype:generate`

- Genereer niet-interactief een project met specifieke archetype- en projectparameters:

`mvn archetype:generate --define archetypeGroupId={{groep_id}} --define archetypeArtifactId={{artefact_id}} --define archetypeVersion={{versie}} --define groupId={{project_groep_id}} --define artifactId={{projectnaam}} --define interactiveMode=false`
