# aws kafka

> Beheer een Amazon MSK (Managed Streaming for Apache Kafka)-cluster.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/kafka/>.

- Maak een nieuw MSK-cluster aan:

`aws kafka create-cluster --cluster-name {{cluster_naam}} --broker-node-group-info instanceType={{instance_type}},clientSubnets={{subnet_id1 subnet_id2 ...}} --kafka-version {{versie}} --number-of-broker-nodes {{aantal}}`

- Beschrijf een MSK-cluster:

`aws kafka describe-cluster --cluster-arn {{cluster_arn}}`

- Toon alle MSK-clusters in de huidige regio:

`aws kafka list-clusters`

- Maak een nieuwe MSK-configuratie aan:

`aws kafka create-configuration --name {{configuratie_naam}} --server-properties file://{{pad/naar/configuratiebestand.txt}}`

- Beschrijf een MSK-configuratie:

`aws kafka describe-configuration --arn {{configuratie_arn}}`

- Toon alle MSK-configuraties in de huidige regio:

`aws kafka list-configurations`

- Werk de MSK-clusterconfiguratie bij:

`aws kafka update-cluster-configuration --cluster-arn {{cluster_arn}} --configuration-info arn={{configuratie_arn}},revision={{configuratie_revisie}}`

- Verwijder het MSK-cluster:

`aws kafka delete-cluster --cluster-arn {{cluster_arn}}`
