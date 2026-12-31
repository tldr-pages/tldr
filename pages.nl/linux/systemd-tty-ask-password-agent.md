# systemd-tty-ask-password-agent

> Toon of verwerk wachtende systemd-wachtwoordverzoeken.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-tty-ask-password-agent.html>.

- Toon alle momenteel wachtende systeemwachtwoordverzoeken:

`systemd-tty-ask-password-agent --list`

- Verwerk wachtwoordverzoeken continu:

`systemd-tty-ask-password-agent --watch`

- Verwerk alle momenteel wachtende systeemwachtwoordverzoeken door de gebruiker te bevragen op de aanroepende TTY:

`systemd-tty-ask-password-agent --query`

- Stuur wachtwoordverzoeken door naar wall in plaats van de gebruiker op de aanroepende TTY te bevragen:

`systemd-tty-ask-password-agent --wall`
