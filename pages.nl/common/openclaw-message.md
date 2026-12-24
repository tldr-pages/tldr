# openclaw message

> Verstuur berichten via OpenClaw-kanalen.
> Meer informatie: <https://docs.openclaw.ai/cli/message>.

- Stuur een bericht naar een telefoonnummer (WhatsApp):

`openclaw message send {{[-t|--target]}} {{+1234567890}} {{[-m|--message]}} "{{Hallo}}"`

- Stuur een bericht naar een specifiek kanaal:

`openclaw message send --channel {{telegram}} {{[-t|--target]}} {{gebruiker_id}} {{[-m|--message]}} "{{Hallo}}"`

- Toon de help:

`openclaw message {{[-h|--help]}}`
