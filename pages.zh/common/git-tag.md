# git tag

> 创建、列出、删除或验证标签。
> 标签是指向某次提交的静态引用。
> 更多信息：<https://git-scm.com/docs/git-tag>。

- 列出所有标签：

`git tag`

- 为当前提交创建指定名称的标签：

`git tag {{标签名}}`

- 为指定提交创建给定名称的标签：

`git tag {{标签名}} {{提交}}`

- 创建带有指定消息的附注标签：

`git tag {{标签名}} {{[-m|--message]}} {{标签消息}}`

- 删除指定名称的标签：

`git tag {{[-d|--delete]}} {{标签名}}`

- 从远程仓库获取最新标签：

`git fetch {{[-t|--tags]}}`

- 将所有标签推送到远程仓库：

`git push --tags`

- 列出所有包含指定提交的标签（未指定时默认为 `HEAD`）：

`git tag --contains {{提交}}`
