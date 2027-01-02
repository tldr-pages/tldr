# sslyze

> Fast and powerful SSL/TLS scanning library and CLI tool.
> More information: <https://nabla-c0d3.github.io/sslyze/documentation/>.

- Scan a host using default settings:

`sslyze {{example.com}}`

- Scan a host on a specific port:

`sslyze {{example.com}}:{{8443}}`

- Scan multiple hosts from a file:

`sslyze --targets_in={{path/to/targets.txt}}`

- Save scan results to a JSON file:

`sslyze --json_out={{path/to/results.json}} {{example.com}}`

- Scan a host via an HTTP proxy:

`sslyze --https_tunnel={{http://proxy_host:port}} {{example.com}}`
