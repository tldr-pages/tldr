# gping

> Ping, but with a graph.
> More information: <https://github.com/orf/gping>.

- Ping a host and display a graph of the response times:

`gping {{example.com}}`

- Ping multiple hosts:

`gping {{example.com example2.org}}`

- Graph the execution time of a command instead of pinging hosts:

`gping --cmd {{cargo build}}`

- Display the last 60 seconds in the graph:

`gping --buffer 60 {{example.com}}`

- Ping a host over IPv4 only:

`gping -4 {{example.com}}`

- Ping a TCP port instead of using ICMP:

`gping --tcp --tcp-port 443 {{example.com}}`
