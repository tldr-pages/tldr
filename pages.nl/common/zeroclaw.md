# zeroclaw

> Snelle, kleine en volledig autonome infrastructuur voor AI-assistenten.
> Sommige subcommando's zoals `onboard`, `models`, `service`, enz. hebben hun eigen documentatie.
> Zie ook: `openclaw`.
> Meer informatie: <https://github.com/zeroclaw-labs/zeroclaw#quick-start>.

- Initialiseer de werkruimte en configuratie (snelle installatie):

`zeroclaw onboard --api-key {{api_sleutel}} --provider {{openrouter|anthropic|openai|...}}`

- Voer de volledige interactieve onboarding-wizard uit:

`zeroclaw onboard --interactive`

- Stuur één bericht naar de AI-agent:

`zeroclaw agent {{[-m|--message]}} "{{Hallo, ZeroClaw!}}"`

- Start de interactieve chatmodus:

`zeroclaw agent`

- Start de gatewayserver (standaard: 127.0.0.1:8080):

`zeroclaw gateway`

- Start de volledig autonome runtime (gateway + kanalen + heartbeat):

`zeroclaw daemon`

- Controleer de systeemstatus:

`zeroclaw status`

- Voer diagnostiek uit:

`zeroclaw doctor`
