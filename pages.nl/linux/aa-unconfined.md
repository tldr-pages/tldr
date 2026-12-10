# aa-unconfined

> Toon processen met open TCP/UDP-poorten waarvoor geen AppArmor-profiel is geladen.
> Meer informatie: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-unconfined.8>.

- Toon onbegrensde processen met het commando `ss` (standaard):

`sudo aa-unconfined`

- Gebruik `netstat` in plaats van `ss` om open netwerksockets te detecteren:

`sudo aa-unconfined --with-netstat`

- Toon alle processen uit `/proc` met TCP/UDP-poorten en zonder AppArmor-profielen (uitgebreider):

`sudo aa-unconfined --paranoid`

- Toon help:

`aa-unconfined {{[-h|--help]}}`
