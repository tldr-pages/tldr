# git fetch

> 从远程仓库下载对象和引用。
> 更多信息：<https://git-scm.com/docs/git-fetch>。

- 从默认的远程仓库获取最新更改（如果已设置）：

`git fetch`

- 从指定的远程仓库获取新分支：

`git fetch {{远程仓库名}}`

- 从所有远程仓库获取最新更改：

`git fetch --all`

- 同时获取远程仓库中的所有标签：

`git fetch {{[-t|--tags]}}`

- 移除指向上游已删除分支的本地引用：

`git fetch {{[-p|--prune]}}`

- 将当前浅克隆分支的历史向前扩展 2 个提交：

`git fetch --deepen 2`

- 无需切换到 `main` 分支即可更新它（相当于在该分支上用 `git pull` 进行快进更新）：

`git fetch {{origin}} main:main`
