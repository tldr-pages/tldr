# rabbitmq-upgrade

> Beheer de upgrade van een RabbitMQ-node.
> Meer informatie: <https://www.rabbitmq.com/docs/man/rabbitmq-upgrade.8>.

- Wacht tot alle quorum-wachtrijen een online quorum boven het minimum hebben:

`rabbitmq-upgrade await_online_quorum_plus_one`

- Zet de node in onderhoudsmodus:

`rabbitmq-upgrade drain`

- Haal de node uit de onderhoudsmodus en zet hem terug in de normale werkingsmodus:

`rabbitmq-upgrade revive`

- Voer taken uit na de upgrade:

`rabbitmq-upgrade post_upgrade`

- Toon de help:

`rabbitmq-upgrade help`
