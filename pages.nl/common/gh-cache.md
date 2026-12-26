# gh cache

> Beheer GitHub Actions-caches.
> Meer informatie: <https://cli.github.com/manual/gh_cache>.

- Toon caches van de huidige repository:

`gh cache {{[ls|list]}}`

- Toon caches van een specifieke repository:

`gh cache {{[ls|list]}} {{[-R|--repo]}} {{eigenaar}}/{{repository}}`

- Toon caches met een specifiek cachesleutelvoorvoegsel:

`gh cache {{[ls|list]}} {{[-k|--key]}} {{sleutelvoorvoegsel}}`

- Toon caches van een specifieke branch:

`gh cache {{[ls|list]}} {{[-r|--ref]}} refs/heads/{{branch_naam}}`

- Toon caches gesorteerd op minst recent gebruikt:

`gh cache {{[ls|list]}} {{[-S|--sort]}} last_accessed_at {{[-O|--order]}} asc`

- Verwijder een cache op id:

`gh cache delete {{cache_id}}`

- Verwijder een cache op sleutel:

`gh cache delete {{cache_sleutel}}`

- Verwijder alle caches:

`gh cache delete {{[-a|--all]}}`
