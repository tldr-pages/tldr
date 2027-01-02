# gradle jar

> Package the compiled classes and resources of a Java project into a JAR file.
> The JAR file is written to `build/libs` by default.
> More information: <https://docs.gradle.org/current/userguide/java_plugin.html#sec:java_tasks>.

- Build the JAR file:

`gradle jar`

- Perform a clean build of the JAR file:

`gradle clean jar`

- Build the JAR file for a specific subproject in a multi-project build:

`gradle :{{subproject}}:jar`

- Rebuild the JAR file even if it is up-to-date:

`gradle jar --rerun`
