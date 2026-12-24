# varnishlog

> Display Varnish logs.
> More information: <https://www.varnish.org/docs/reference/varnishlog/>.

- Display logs in real time:

`varnishlog`

- Only display requests to a specific domain:

`varnishlog -q 'ReqHeader eq "Host: {{example.com}}"'`

- Only display POST requests:

`varnishlog -q 'ReqMethod eq "{{POST}}"'`

- Only display requests to a specific path:

`varnishlog -q 'ReqURL eq "/{{path}}"'`

- Only display requests to paths matching a `regex`:

`varnishlog -q 'ReqURL ~ "{{regex}}"'`
