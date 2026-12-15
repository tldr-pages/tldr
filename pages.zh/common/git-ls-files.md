# git ls-files

> 显示索引（暂存区）和工作区中的文件信息。
> 更多信息：<https://git-scm.com/docs/git-ls-files>。

- 列出已删除但尚未暂存的文件：

`git ls-files {{[-d|--deleted]}}`

- 列出已修改或已删除但尚未暂存的文件：

`git ls-files {{[-m|--modified]}}`

- 列出所有未跟踪的文件，包括被忽略的文件（例如 `.gitignore` 中的 `*.log` 匹配的 `debug.log`）：

`git ls-files {{[-o|--others]}}`

- 列出未跟踪的文件，排除被忽略的文件：

`git ls-files {{[-o|--others]}} --exclude-standard`
