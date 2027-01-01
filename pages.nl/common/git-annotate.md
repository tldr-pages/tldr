# git annotate

> Toon de commit-hash en de laatste auteur bij elke regel van een bestand.
> Zie `git blame`, dat de voorkeur heeft boven `git annotate`.
> `git annotate` is bedoeld voor mensen die bekend zijn met andere versiebeheersystemen.
> Meer informatie: <https://git-scm.com/docs/git-annotate>.

- Toon een bestand met de auteursnaam en commit-hash vóór elke regel:

`git annotate {{pad/naar/bestand}}`

- Toon een bestand met het e-mailadres van de auteur en de commit-hash vóór elke regel:

`git annotate {{[-e|--show-email]}} {{pad/naar/bestand}}`

- Toon alleen de regels van de functie waarvan de naam overeenkomt met een `regex`:

`git annotate -L :{{regex}} {{pad/naar/bestand}}`
