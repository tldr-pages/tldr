# rabbitmq-queues

> Beheer RabbitMQ-wachtrijen.
> Meer informatie: <https://www.rabbitmq.com/docs/man/rabbitmq-queues.8>.

- Laat quorum-wachtrijclusters groeien door een lid toe te voegen op de opgegeven node:

`rabbitmq-queues grow {{node}} {{all|even}}`

- Herbalanceer de leaders van gerepliceerde wachtrijen over de nodes:

`rabbitmq-queues rebalance {{all|quorum|stream}}`

- Laat quorum-wachtrijclusters krimpen door alle leden op de opgegeven node te verwijderen:

`rabbitmq-queues shrink {{node}}`

- Voeg een quorum-wachtrijlid toe op de opgegeven node:

`rabbitmq-queues add_member {{wachtrij}} {{node}}`

- Verwijder een quorum-wachtrijlid op de opgegeven node:

`rabbitmq-queues delete_member {{wachtrij}} {{node}}`

- Toon de quorumstatus van een quorum-wachtrij:

`rabbitmq-queues quorum_status {{wachtrij}}`
