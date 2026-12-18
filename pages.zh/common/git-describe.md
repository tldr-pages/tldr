# git describe

> 根据已有的引用为 Git 对象生成易读的名称。
> 更多信息：<https://git-scm.com/docs/git-describe>。

- 为当前提交生成唯一名称（包含最近的附注标签、自该标签以来的提交次数和提交的短哈希值）：

`git describe`

- 生成名称时，用至少 4 位十六进制数字表示提交的短哈希值：

`git describe --abbrev=4`

- 生成包含标签等引用路径的名称：

`git describe --all`

- 描述指定的 Git 标签：

`git describe {{v1.0.0}}`

- 为指定分支的最新提交生成名称：

`git describe {{分支名}}`
