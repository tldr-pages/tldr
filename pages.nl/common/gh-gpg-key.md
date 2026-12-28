# gh gpg-key

> Beheer GPG-sleutels die zijn geregistreerd bij het geautoriseerde GitHub-account.
> Zie ook: `gpg`.
> Meer informatie: <https://cli.github.com/manual/gh_gpg-key>.

- Toon GPG-sleutels in het geautoriseerde GitHub-account:

`gh gpg-key {{[ls|list]}}`

- Voeg een GPG-sleutel toe aan het geautoriseerde GitHub-account door het sleutelbestand op te geven:

`gh gpg-key add {{pad/naar/sleutelbestand}}`

- Voeg een GPG-sleutel toe aan het geautoriseerde GitHub-account door de sleutel-ID op te geven:

`gpg {{[-a|--armor]}} --export {{sleutel_id}} | gh gpg-key add -`

- Verwijder een GPG-sleutel uit het geautoriseerde GitHub-account:

`gh gpg-key delete {{sleutel_id}}`
