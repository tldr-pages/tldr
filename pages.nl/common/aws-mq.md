# aws mq

> Definieer en beheer berichtbrokers in AWS.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/mq/>.

- Maak een broker aan:

`aws mq create-broker --host-instance-type {{instance_type}} --broker-name {{broker_naam}} --engine-type {{ACTIVEMQ|RABBITMQ}} {{--publicly-accessible|--no-publicly-accessible}}`

- Toon alle brokers:

`aws mq list-brokers`

- Beschrijf een specifieke broker:

`aws mq describe-broker --broker-id {{broker_id}}`
