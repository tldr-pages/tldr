# mvn site

> Genereer een projectwebsite op basis van de informatie in het bestand `pom.xml`.
> Meer informatie: <https://maven.apache.org/plugins/maven-site-plugin/usage.html>.

- Genereer een projectsite met de site-plugin:

`mvn site`

- Genereer een site voor een specifiek Maven-project (build met meerdere modules):

`mvn site {{[-pl|--projects]}} {{modulenaam}}`

- Verwijder eerdere site-output voordat een nieuwe wordt gegenereerd:

`mvn clean site`

- Sla tests over tijdens het genereren van de site:

`mvn site {{[-D|--define]}} skipTests`

- Genereer de site en deploy deze naar de externe server:

`mvn site-deploy`
