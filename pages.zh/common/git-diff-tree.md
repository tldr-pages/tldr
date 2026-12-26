# git diff-tree

> 比较两个树对象中各个 blob 的内容和文件模式。
> 更多信息：<https://git-scm.com/docs/git-diff-tree>。

- 比较两个树对象：

`git diff-tree {{树对象1}} {{树对象2}}`

- 显示两个指定提交之间的更改：

`git diff-tree -r {{提交1}} {{提交2}}`

- 以补丁格式显示更改：

`git diff-tree {{[-p|--patch]}} {{树对象1}} {{树对象2}}`

- 按指定路径筛选更改：

`git diff-tree {{树对象1}} {{树对象2}} -- {{路径/到/文件或目录}}`
