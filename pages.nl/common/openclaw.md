# openclaw

> Een persoonlijke AI-assistent die je op je eigen apparaten draait.
> Sommige subcommando's zoals `onboard`, `agent`, `doctor`, enz. hebben hun eigen documentatie.
> Zie ook: `zeroclaw`.
> Meer informatie: <https://docs.openclaw.ai/cli>.

- Voer de onboarding-wizard uit om de gateway en kanalen in te stellen:

`openclaw onboard --install-daemon`

- Start de gatewayserver:

`openclaw gateway --allow-unconfigured --port {{18789}} --verbose`

- Stuur een bericht naar een contactpersoon:

`openclaw message send {{[-t|--target]}} {{+1234567890}} {{[-m|--message]}} "{{Hallo}}"`

- Praat met de assistent met één bericht:

`openclaw agent {{[-m|--message]}} "{{Verzendchecklist}}"`

- Start de interactieve chatmodus:

`openclaw agent`

- Voer diagnostiek uit en controleer de systeemstatus:

`openclaw doctor`

- Werk OpenClaw bij naar de nieuwste versie:

`openclaw update`

- Toon geconfigureerde kanalen:

`openclaw channels list`
