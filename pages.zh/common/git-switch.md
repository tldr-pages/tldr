# git switch

> 切换 Git 分支。要求 Git 版本在 2.23 以上。
> 另请参阅：`git checkout`。
> 更多信息：<https://git-scm.com/docs/git-switch>。

- 切换到一个已有的分支：

`git switch {{分支名字}}`

- 创建并切换到一个新分支：

`git switch {{[-c|--create]}} {{分支名字}}`

- 创建并切换到基于某个提交的新分支：

`git switch {{[-c|--create]}} {{分支名字}} {{指定提交}}`

- 切换到之前的分支：

`git switch -`

- 切换到一个分支，并更新所有匹配的子模块：

`git switch --recurse-submodules {{分支名字}}`

- 切换到一个分支，并和当前分支以及暂未提交的修改进行三方合并：

`git switch {{[-m|--merge]}} {{分支名字}}`

- 切换到指定的标签或提交，使 HEAD 处于分离状态：

`git switch {{[-d|--detach]}} {{标签|提交}}`

- 创建一个跟踪指定远程分支的本地分支，并切换到该分支：

`git switch {{[-t|--track]}} {{远程仓库名}}/{{分支名字}}`
