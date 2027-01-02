# git feature

> Maak featurebranches aan of voeg ze samen.
> Featurebranches volgen het formaat feature/naam.
> Meer informatie: <https://manned.org/git-feature>.

- Maak een nieuwe featurebranch aan en wissel ernaartoe:

`git feature {{feature_branch}}`

- Voeg een featurebranch samen met de huidige branch en maak een samenvoegingscommit:

`git feature finish {{feature_branch}}`

- Voeg een featurebranch samen met de huidige branch en squash de wijzigingen in één commit:

`git feature finish --squash {{feature_branch}}`

- Stuur wijzigingen van een specifieke featurebranch naar de bijbehorende remote branch:

`git feature {{feature_branch}} {{[-r|--remote]}} {{externe_naam}}`
