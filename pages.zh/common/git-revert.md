# git revert

> 创建新提交，撤销先前提交所做的更改。
> 更多信息：<https://git-scm.com/docs/git-revert>。

- 撤销最近一次提交：

`git revert HEAD`

- 撤销倒数第 5 次提交：

`git revert HEAD~4`

- 撤销指定提交：

`git revert {{0c01a9}}`

- 撤销多个提交：

`git revert {{分支名~5}}..{{分支名~2}}`

- 将撤销产生的更改应用到工作区，不创建新提交：

`git revert {{[-n|--no-commit]}} {{0c01a9}}..{{9a1743}}`

- 发生合并冲突后，中止撤销操作：

`git revert --abort`
