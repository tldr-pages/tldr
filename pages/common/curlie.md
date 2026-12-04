# curlie

> The power of curl, the ease of use of httpie.
> See also: `xh`.
> More information: <https://github.com/rs/curlie>.

- Send a GET request:

`curlie {{example.com}}`

- Send a POST request with a JSON field:

`curlie POST {{example.com}} name={{value}}`

- Send a custom header:

`curlie {{example.com}} X-API-Token:{{value}}`

- Add a URL query parameter:

`curlie {{example.com}} q=={{value}}`

- Send a raw JSON value instead of a string:

`curlie POST {{example.com}} id:=1`

- Send a HEAD request:

`curlie HEAD {{example.com}}`

- Pretty-print the response output:

`curlie --pretty {{example.com}}`

- Download the response body to a file:

`curlie -o {{path/to/file}} {{example.com}}`
