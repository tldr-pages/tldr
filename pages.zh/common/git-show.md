# git show

> 显示各种类型的 Git 对象（提交、标签等）。
> 更多信息：<https://git-scm.com/docs/git-show>。

- 显示最近一次提交的信息（哈希值、提交消息、更改及其他元数据）：

`git show`

- 显示指定提交、标签或分支的信息（如用 `HEAD` 表示最近一次提交）：

`git show {{提交|标签|分支}}`

- 显示指定提交的更改摘要：

`git show --summary {{提交}}`

- 比较各行时忽略空白字符：

`git show {{[-w|--ignore-all-space]}}`

- 用一行显示提交消息，不显示差异：

`git show --oneline {{[-s|--no-patch]}} {{提交}}`

- 显示已更改文件的差异统计信息（如新增和删除的行数）：

`git show --stat {{提交}}`

- 简要列出指定提交中更改的所有文件（包括修改、新增和删除的文件）：

`git show --name-only {{提交}}`

- 显示文件在指定版本（如分支、标签或提交）中的内容：

`git show {{版本}}:{{路径/到/文件}}`
