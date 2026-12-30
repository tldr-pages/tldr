# glab completion

> Generate shell completion scripts.
> More information: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/completion/_index.md>.

- Print the Bash completion script:

`glab completion -s bash`

- Print the Zsh completion script:

`glab completion -s zsh`

- Print the fish completion script:

`glab completion -s fish`

- Load completions in the current Zsh session:

`source <(glab completion -s zsh); compdef _glab glab`

- Generate completions without descriptions:

`glab completion -s bash --no-desc`

- Save the Bash completions to load them in every new session:

`glab completion -s bash > /etc/bash_completion.d/glab`
