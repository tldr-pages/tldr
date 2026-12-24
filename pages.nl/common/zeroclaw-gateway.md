# zeroclaw gateway

> Start de gatewayserver voor ZeroClaw (webhooks en API).
> Meer informatie: <https://github.com/zeroclaw-labs/zeroclaw#quick-start>.

- Start de gateway op de standaardpoort (8080):

`zeroclaw gateway`

- Start de gateway op een specifieke poort:

`zeroclaw gateway {{[-p|--port]}} {{8080}}`

- Start de gateway op een willekeurige beschikbare poort:

`zeroclaw gateway {{[-p|--port]}} 0`

- Start de gateway op een specifieke host:

`zeroclaw gateway --host {{0.0.0.0}} {{[-p|--port]}} {{8080}}`

- Toon de help:

`zeroclaw gateway {{[-h|--help]}}`
