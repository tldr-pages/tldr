# git hash-object

> 计算内容的唯一哈希值，也可创建指定类型的对象。
> 更多信息：<https://git-scm.com/docs/git-hash-object>。

- 计算对象 ID，但不存储对象：

`git hash-object {{路径/到/文件}}`

- 计算对象 ID 并将对象存入 Git 对象数据库：

`git hash-object -w {{路径/到/文件}}`

- 指定对象类型并计算对象 ID：

`git hash-object -t {{blob|commit|tag|tree}} {{路径/到/文件}}`

- 从标准输入读取内容并计算对象 ID：

`cat {{路径/到/文件}} | git hash-object --stdin`
