# wait4x dns

> Check DNS records for a domain until they match the expected values.
> More information: <https://github.com/wait4x/wait4x#dns-checking>.

- Check that A records exist for a domain:

`wait4x dns A {{example.com}}`

- Check that A records contain a specific IPv4 address:

`wait4x dns A {{example.com}} --expect-ip {{1.1.1.1}}`

- Check A records using a specific nameserver:

`wait4x dns A {{example.com}} --nameserver {{8.8.8.8:53}}`

- Check that MX records contain a specific mail server:

`wait4x dns MX {{example.com}} --expect-domain {{mail.example.com}}`

- Check that TXT records contain a specific value:

`wait4x dns TXT {{example.com}} --expect-value "{{v=spf1}}"`
