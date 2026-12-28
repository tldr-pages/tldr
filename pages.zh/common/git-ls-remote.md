# git ls-remote

> 根据远程仓库的名称或 URL 列出其中的引用。
> 未指定名称或 URL 时，使用上游分支所在的远程仓库。如果未配置上游分支，则使用远程仓库 origin。
> 更多信息：<https://git-scm.com/docs/git-ls-remote>。

- 显示默认远程仓库中的所有引用：

`git ls-remote`

- 仅显示默认远程仓库中的分支引用：

`git ls-remote --heads`

- 仅显示默认远程仓库中的标签引用：

`git ls-remote {{[-t|--tags]}}`

- 根据名称或 URL 显示远程仓库中的所有引用：

`git ls-remote {{远程仓库地址}}`

- 显示远程仓库中与指定模式匹配的引用：

`git ls-remote {{远程仓库名}} "{{模式}}"`
