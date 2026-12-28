# git worktree

> 管理同一仓库的多个工作树。
> 更多信息：<https://git-scm.com/docs/git-worktree>。

- 创建与分支同名的工作树目录（若分支不存在，则创建该分支）：

`git worktree add {{分支名}}`

- 创建新目录并将指定分支检出到该目录：

`git worktree add {{路径/到/目录}} {{分支名}}`

- 创建新目录并将新分支检出到该目录：

`git worktree add {{路径/到/目录}} -b {{新分支名}}`

- 列出所有工作树目录（包括主工作树目录）：

`git worktree list`

- 将现有工作树移动到新位置：

`git worktree move {{路径/到/工作树}} {{路径/到/新工作树}}`

- 删除工作树目录及其元数据（仅限没有未提交更改的工作树）：

`git worktree remove {{路径/到/工作树}}`

- 清理手动删除工作树目录后残留的元数据：

`git worktree prune`
