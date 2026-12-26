# git rev-parse

> 显示与版本相关的元数据。
> 更多信息：<https://git-scm.com/docs/git-rev-parse>。

- 获取指定分支的提交哈希值：

`git rev-parse {{分支名}}`

- 获取当前分支的名称：

`git rev-parse --abbrev-ref {{HEAD}}`

- 获取仓库根目录的绝对路径：

`git rev-parse --show-toplevel`
