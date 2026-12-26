# git symbolic-ref

> 读取、修改或删除存储引用的文件。
> 更多信息：<https://git-scm.com/docs/git-symbolic-ref>。

- 以指定名称保存符号引用：

`git symbolic-ref refs/{{名称}} {{引用}}`

- 以指定名称保存符号引用，并附上说明更新原因的消息：

`git symbolic-ref -m "{{消息}}" refs/{{名称}} refs/heads/{{分支名}}`

- 按名称读取符号引用：

`git symbolic-ref refs/{{名称}}`

- 按名称删除符号引用：

`git symbolic-ref {{[-d|--delete]}} refs/{{名称}}`

- 在脚本中使用 `--quiet` 隐藏错误信息，并使用 `--short` 简化输出（将“refs/heads/X”显示为“X”）：

`git symbolic-ref {{[-q|--quiet]}} --short refs/{{名称}}`
