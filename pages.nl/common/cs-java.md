# cs java

> De commando's `java` en `java-home` halen JVM's op en installeren ze. Het commando `java` voert ze ook uit.
> Meer informatie: <https://get-coursier.io/docs/cli-java>.

- Toon de Java-versie met coursier:

`cs java -version`

- Roep een specifieke Java-versie aan met aangepaste eigenschappen via coursier:

`cs java --jvm {{jvm_naam}}:{{jvm_versie}} -Xmx32m -X{{andere_jvm_optie}} -jar {{pad/naar/jar_naam}}.jar`

- Toon alle beschikbare JVM's in de standaardindex van coursier:

`cs java --available`

- Toon alle geïnstalleerde JVM's op het systeem met hun eigen locatie:

`cs java --installed`

- Stel een specifieke JVM eenmalig in als standaard voor de huidige shell:

`cs java --jvm {{jvm_naam}}:{{jvm_versie}} --env`

- Maak de wijzigingen aan de standaard JVM-instellingen ongedaan:

`eval "$(cs java --disable)"`

- Stel een specifieke JVM in als standaard voor het hele systeem:

`cs java --jvm {{jvm_naam}}:{{jvm_versie}} --setup`
