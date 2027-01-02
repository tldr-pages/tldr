# git request-pull

> Genereer een verzoek aan het upstreamproject om wijzigingen in zijn tree op te nemen.
> Meer informatie: <https://git-scm.com/docs/git-request-pull>.

- Maak een verzoek met een samenvatting van de wijzigingen tussen de v1.1-release en een opgegeven branch:

`git request-pull {{v1.1}} {{https://example.com/project}} {{branch_naam}}`

- Maak een verzoek met een samenvatting van de wijzigingen tussen de v0.1-release en een lokale branch die onder een andere naam naar de remote is gepusht:

`git request-pull {{v0.1}} {{https://example.com/project}} {{lokale_branch}}:{{externe_branch}}`
