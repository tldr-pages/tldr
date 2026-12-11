# zeroclaw daemon

> Start de volledig autonome runtime voor ZeroClaw (gateway + kanalen + heartbeat).
> Meer informatie: <https://github.com/zeroclaw-labs/zeroclaw#quick-start>.

- Start de daemon op de standaardpoort (8080):

`zeroclaw daemon`

- Start de daemon op een specifieke poort:

`zeroclaw daemon {{[-p|--port]}} {{8080}}`

- Start de daemon op een willekeurige beschikbare poort:

`zeroclaw daemon {{[-p|--port]}} 0`

- Start de daemon op een specifieke host:

`zeroclaw daemon --host {{0.0.0.0}} {{[-p|--port]}} {{8080}}`

- Toon de help:

`zeroclaw daemon {{[-h|--help]}}`
