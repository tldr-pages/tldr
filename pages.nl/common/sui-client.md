# sui client

> Publiceer smart contracts, haal objectinformatie op, voer transacties uit en meer.
> Meer informatie: <https://docs.sui.io/references/cli/client>.

- Maak een nieuw adres aan met het ED25519-schema:

`sui client new-address ed25519 {{adresalias}}`

- Maak een nieuwe testnet-omgeving aan met een RPC-URL en alias:

`sui client new-env --rpc https://fullnode.testnet.sui.io:443 --alias testnet`

- Schakel over naar het adres van je keuze (accepteert ook een alias):

`sui client switch --address {{adresalias}}`

- Schakel over naar de opgegeven omgeving:

`sui client switch --env {{omgevingsalias}}`

- Publiceer een smart contract:

`sui client publish {{pad/naar/pakket}}`

- Werk samen met de Sui-faucet:

`sui client faucet {{subcommando}}`

- Toon de gasmunten van het opgegeven adres (accepteert ook een alias):

`sui client gas {{adres}}`

- Maak, onderteken en voer programmeerbare transactieblokken uit:

`sui client ptb {{opties}} {{subcommando}}`
