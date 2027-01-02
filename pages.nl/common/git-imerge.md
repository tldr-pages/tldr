# git imerge

> Voer stapsgewijs een samenvoeging of rebase uit tussen twee Git-branches.
> Conflicten tussen branches worden teruggebracht tot paren van afzonderlijke commits, om het oplossen van conflicten te vereenvoudigen.
> Meer informatie: <https://github.com/mhagger/git-imerge>.

- Start een imerge-rebase (check eerst de te rebasen branch uit):

`git imerge rebase {{doelbranch_voor_rebase}}`

- Start een imerge-samenvoeging (check eerst de branch uit waarin je wilt samenvoegen):

`git imerge merge {{samen_te_voegen_branch}}`

- Toon een ASCII-diagram van een lopende samenvoeging of rebase:

`git imerge diagram`

- Ga verder met de imerge-bewerking nadat je de conflicten hebt opgelost (voer eerst `git add` uit op de conflicterende bestanden):

`git imerge continue --no-edit`

- Rond de imerge-bewerking af nadat alle conflicten zijn opgelost:

`git imerge finish`

- Breek de imerge-bewerking af en keer terug naar de vorige branch:

`git imerge remove && git checkout {{vorige_branch}}`
