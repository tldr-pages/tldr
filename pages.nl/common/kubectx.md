# kubectx

> Hulpmiddel om `kubectl`-contexten te beheren en ertussen te schakelen.
> Meer informatie: <https://manned.org/kubectx>.

- Toon de contexten:

`kubectx`

- Schakel naar een benoemde context:

`kubectx {{naam}}`

- Schakel naar de vorige context:

`kubectx -`

- Hernoem een benoemde context:

`kubectx {{alias}}={{naam}}`

- Toon de huidige benoemde context:

`kubectx {{[-c|--current]}}`

- Verwijder een benoemde context:

`kubectx -d {{naam}}`
