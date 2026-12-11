# cs launch

> Start een applicatie op naam rechtstreeks vanuit Maven-afhankelijkheden zonder deze te hoeven installeren.
> Meer informatie: <https://get-coursier.io/docs/cli-launch>.

- Start een specifieke applicatie met argumenten:

`cs launch {{applicatienaam}} -- {{argument1 argument2 ...}}`

- Start een specifieke applicatieversie met argumenten:

`cs launch {{applicatienaam}}:{{applicatieversie}} -- {{argument1 argument2 ...}}`

- Start een specifieke versie van een applicatie en geef op welk het hoofdbestand is:

`cs launch {{groep_id}}:{{artefact_id}}:{{artefact_versie}} --main-class {{pad/naar/main_class_bestand}}`

- Start een applicatie met specifieke Java-opties en JVM-geheugenopties:

`cs launch --java-opt {{-Doptie_naam1:optie_waarde1 -Doptie_naam2:optie_waarde2 ...}} --java-opt {{-Xjvm_optie1 -Xjvm_optie2 ...}} {{applicatienaam}}`
