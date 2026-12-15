# git fetch

> 从远程仓库下载对象和引用。
> 更多信息：<https://git-scm.com/docs/git-fetch>。

- 从默认的远程仓库获取最新更改（如果已设置）：

`git fetch`

- 从指定的远程仓库（例如 `origin`）获取新分支：

`git fetch {{远程仓库名}}`

- 从所有远程仓库获取最新更改：

`git fetch --all`

- 同时获取远程仓库中的所有标签：

`git fetch {{[-t|--tags]}}`

- 清理失效的远程跟踪分支（例如远程删除 `feature/search` 后，移除本地的 `origin/feature/search`）：

`git fetch {{[-p|--prune]}}`

- 将浅克隆的历史向前扩展 2 个提交：

`git fetch --deepen 2`

- 不切换分支，将本地 `main` 分支快进到远程 `main` 分支的最新提交：

`git fetch {{origin}} main:main`
