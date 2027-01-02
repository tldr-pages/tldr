# git secret

> Sla privégegevens op in een Git-repository. Geschreven in Bash.
> Meer informatie: <https://github.com/sobolevn/git-secret>.

- Initialiseer `git-secret` in een lokale repository:

`git secret init`

- Geef toegang aan het e-mailadres van de huidige Git-gebruiker:

`git secret tell -m`

- Geef toegang via e-mailadres:

`git secret tell {{e-mailadres}}`

- Trek toegang in via e-mailadres:

`git secret killperson {{e-mailadres}}`

- Toon e-mailadressen met toegang tot geheimen:

`git secret whoknows`

- Registreer een geheim bestand:

`git secret add {{pad/naar/bestand}}`

- Versleutel geheimen:

`git secret hide`

- Ontsleutel geheime bestanden:

`git secret reveal`
