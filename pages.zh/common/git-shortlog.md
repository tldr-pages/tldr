# git shortlog

> 汇总 `git log` 的输出。
> 更多信息：<https://git-scm.com/docs/git-shortlog>。

- 查看所有提交的摘要，按作者姓名分组并按字母顺序排列：

`git shortlog`

- 查看所有提交的摘要，按提交次数排序：

`git shortlog {{[-n|--numbered]}}`

- 查看所有提交的摘要，按提交者身份（姓名和邮箱）分组：

`git shortlog {{[-c|--committer]}}`

- 查看最近 5 次提交的摘要（即指定修订版本范围）：

`git shortlog HEAD~5..HEAD`

- 查看当前分支上各作者的姓名、邮箱和提交次数：

`git shortlog {{[-sne|--summary --numbered --email]}}`

- 查看所有分支上各作者的姓名、邮箱和提交次数：

`git shortlog {{[-sne|--summary --numbered --email]}} --all`
