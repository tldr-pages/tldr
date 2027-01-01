# zeroclaw agent

> Start de AI-agentlus om met ZeroClaw te communiceren.
> Meer informatie: <https://github.com/zeroclaw-labs/zeroclaw#quick-start>.

- Stuur één bericht naar de AI-agent:

`zeroclaw agent {{[-m|--message]}} "{{Hallo, ZeroClaw!}}"`

- Start de interactieve chatmodus:

`zeroclaw agent`

- Stuur een bericht met een specifieke provider:

`zeroclaw agent {{[-m|--message]}} "{{Hallo}}" {{[-p|--provider]}} {{anthropic}}`

- Stuur een bericht met een specifiek model:

`zeroclaw agent {{[-m|--message]}} "{{Hallo}}" --model {{anthropic/claude-sonnet-4-20250514}}`

- Stuur een bericht met een aangepaste temperatuur:

`zeroclaw agent {{[-m|--message]}} "{{Hallo}}" {{[-t|--temperature]}} {{0.5}}`

- Stuur een bericht en koppel een hardware-randapparaat:

`zeroclaw agent {{[-m|--message]}} "{{Hallo}}" --peripheral {{nucleo-f401re:/dev/ttyACM0}}`

- Toon de help:

`zeroclaw agent {{[-h|--help]}}`
