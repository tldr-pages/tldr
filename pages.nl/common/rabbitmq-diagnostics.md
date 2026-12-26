# rabbitmq-diagnostics

> Diagnosticeer, monitor en voer gezondheidscontroles uit op RabbitMQ-nodes.
> Veel subopdrachten worden doorgegeven aan `rabbitmqctl`.
> Meer informatie: <https://www.rabbitmq.com/docs/man/rabbitmq-diagnostics.8>.

- Toon resourcealarmen:

`rabbitmq-diagnostics alarms`

- Toon de certificaten van de node:

`rabbitmq-diagnostics certificates`

- Controleer of RabbitMQ draait op de opgegeven node:

`rabbitmq-diagnostics check_running --node {{node}}`

- Voer peer discovery uit:

`rabbitmq-diagnostics discover_peers`

- Toon listeners (gebonden sockets):

`rabbitmq-diagnostics listeners`

- Toon de laatste `n` logregels van de opgegeven node:

`rabbitmq-diagnostics log_tail --number {{n}} --node {{node}}`
