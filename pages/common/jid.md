# jid

> Json incremental digger.
> Interactively explores JSON with jq-like queries, completion, and JMESPath support.
> More information: <https://github.com/simeji/jid>.

- Interactively explore a JSON file:

`jid < {{path/to/file.json}}`

- Start exploring with an initial query:

`jid {{foo.bar}} < {{path/to/file.json}}`

- Pretty-print the result:

`jid -p < {{path/to/file.json}}`

- Print the resolved query string instead of the result:

`jid -q < {{path/to/file.json}}`

- Pipe JSON from a command into jid:

`curl {{example.com/data.json}} | jid`

- Print the version:

`jid --version`
