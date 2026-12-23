# rabbitmq-streams

> Beheer RabbitMQ-streams.
> Meer informatie: <https://www.rabbitmq.com/docs/man/rabbitmq-streams.8>.

- Voeg een streamreplica toe op de opgegeven node:

`rabbitmq-streams add_replica {{stream}} {{node}}`

- Verwijder een streamreplica op de opgegeven node:

`rabbitmq-streams delete_replica {{stream}} {{node}}`

- Toon de status van een stream:

`rabbitmq-streams stream_status {{stream}}`

- Herstart een stream:

`rabbitmq-streams restart_stream {{stream}}`

- Toon streamverbindingen:

`rabbitmq-streams list_stream_connections`

- Toon alle stream-consumers:

`rabbitmq-streams list_stream_consumers`

- Toon alle stream-publishers:

`rabbitmq-streams list_stream_publishers`

- Toon trackinginformatie van een stream:

`rabbitmq-streams list_stream_tracking {{stream}}`
