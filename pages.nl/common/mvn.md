# mvn

> Apache Maven: bouw en beheer op Java gebaseerde projecten.
> Meer informatie: <https://manned.org/mvn>.

- Compileer een project:

`mvn compile`

- Compileer en verpak de gecompileerde code in het distribueerbare formaat, zoals een `jar`:

`mvn package`

- Compileer en verpak, waarbij unit tests worden overgeslagen:

`mvn package {{[-D|--define]}} skipTests`

- Installeer het gebouwde pakket in de lokale maven-repository (dit roept ook de commando's compile en package aan):

`mvn install`

- Verwijder build-artefacten uit de doelmap (target):

`mvn clean`

- Voer eerst een clean uit en roep daarna de package-fase aan:

`mvn clean package`

- Voer een clean uit en verpak de code daarna met een opgegeven buildprofiel:

`mvn clean {{[-P|--activate-profiles]}} {{profiel}} package`

- Voer een klasse met een main-methode uit:

`mvn exec:java {{[-D|--define]}} exec.mainClass="{{com.example.Main}}" {{[-D|--define]}} exec.args="{{argument1 argument2 ...}}"`
