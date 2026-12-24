# git rev-list

> 按时间倒序列出修订版本（提交）。
> 更多信息：<https://git-scm.com/docs/git-rev-list>。

- 列出当前分支上的所有提交：

`git rev-list HEAD`

- 显示当前分支上最近一次更改指定文件（新增、修改或删除）的提交：

`git rev-list {{[-n|--max-count]}} 1 HEAD -- {{路径/到/文件}}`

- 列出指定分支上晚于指定日期的提交：

`git rev-list --since "{{2019-12-01 00:00:00}}" {{分支名}}`

- 列出指定提交及其历史中的所有合并提交：

`git rev-list --merges {{提交}}`

- 统计自指定标签以来的提交次数：

`git rev-list {{标签名}}..HEAD --count`
