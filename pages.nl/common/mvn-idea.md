# mvn idea

> Genereer IntelliJ IDEA-projectbestanden (`.ipr`, `.iml` en `.iws`) voor een Maven-project.
> Opmerking: Deze plugin is buiten gebruik gesteld en wordt niet meer onderhouden.
> Meer informatie: <https://maven.apache.org/plugins/maven-idea-plugin/usage.html>.

- Genereer alle IntelliJ IDEA-projectbestanden:

`mvn idea:idea`

- Genereer alleen het projectbestand (`.ipr`):

`mvn idea:project`

- Genereer alleen het workspace-bestand (`.iws`):

`mvn idea:workspace`

- Genereer alleen modulebestanden (`.iml`):

`mvn idea:module`

- Verwijder alle gegenereerde projectbestanden:

`mvn idea:clean`
