# git describe

> 根据已有的引用为 Git 对象生成易读的名称。
> 更多信息：<https://git-scm.com/docs/git-describe>。

- 为当前提交生成名称（例如 `v1.0.0-3-g236d53f`，表示附注标签 `v1.0.0` 之后有 3 次提交，当前提交的短哈希值为 `236d53f`）：

`git describe`

- 用至少 4 位十六进制数字表示提交的短哈希值：

`git describe --abbrev=4`

- 使用任意引用生成名称，包括分支、远程跟踪分支和轻量标签：

`git describe --all`

- 描述指定的 Git 标签：

`git describe {{v1.0.0}}`

- 为指定分支的最新提交生成名称：

`git describe {{分支名}}`
