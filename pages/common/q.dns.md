# q

> Execute DNS queries with support for UDP, TCP, DoT, DoH, DoQ and ODoH.
> More information: <https://github.com/natesales/q>.

- Look up all default records for a domain:

`q {{example.com}}`

- Look up several specific records for a domain at the same time:

`q {{example.com}} {{TYPE1 TYPE2 ...}}`

- Look up a record for a domain querying a specific server over HTTPS version 3:

`q {{example.com}} {{A|MX|TXT|CNAME|NS|...}} @{{https://ledns.eu/dns-query}} --http3`

- Look up a record for a domain querying a specific server over QUIC and formatting to JSON:

`q {{example.com}} {{A|MX|TXT|CNAME|NS|...}} @{{quic://ledns.eu:8853}} {{[-f|--format]}} json`

- Perform a reverse DNS lookup for an IP address:

`q {{[-x|--reverse]}} {{51.75.96.82}}`

- Request DNSSEC records by setting the DO bit:

`q {{example.com}} {{A|MX|TXT|CNAME|NS|...}} {{[-d|--dnssec]}}`
