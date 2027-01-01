# git difftool

> Toon bestandswijzigingen met externe diff-tools. Accepteert dezelfde opties en argumenten als `git diff`.
> Zie ook: `git diff`.
> Meer informatie: <https://git-scm.com/docs/git-difftool>.

- Toon beschikbare diff-tools:

`git difftool --tool-help`

- Stel Meld in als standaard diff-tool:

`git config --global diff.tool "meld"`

- Gebruik de standaard diff-tool om gestagede wijzigingen te tonen:

`git difftool --staged`

- Gebruik een specifieke tool om wijzigingen sinds een opgegeven commit te tonen:

`git difftool {{[-t|--tool]}} {{opendiff}} {{commit}}`
