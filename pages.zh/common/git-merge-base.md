# git merge-base

> 查找两个提交的共同祖先。
> 更多信息：<https://git-scm.com/docs/git-merge-base>。

- 输出两个提交的最佳共同祖先：

`git merge-base {{提交1}} {{提交2}}`

- 输出两个提交的所有最佳共同祖先：

`git merge-base {{[-a|--all]}} {{提交1}} {{提交2}}`

- 检查某个提交是否为指定提交的祖先：

`git merge-base --is-ancestor {{祖先提交}} {{提交}}`
