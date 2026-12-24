# git for-each-ref

> 列出 Git 仓库中的引用（分支、标签），可指定输出格式。
> 更多信息：<https://git-scm.com/docs/git-for-each-ref>。

- 列出所有引用（分支和标签）：

`git for-each-ref`

- 仅列出分支：

`git for-each-ref refs/heads/`

- 仅列出标签：

`git for-each-ref refs/tags/`

- 显示已合并到 `HEAD` 的分支：

`git for-each-ref --merged HEAD refs/heads/`

- 列出所有引用的短名称：

`git for-each-ref --format "%(refname:short)"`

- 按提交者日期对引用排序（最新的在前）：

`git for-each-ref --sort -committerdate`

- 按提交者日期对引用排序（最早的在前）：

`git for-each-ref --sort committerdate`

- 限制输出的引用数量：

`git for-each-ref --count {{数量}}`
