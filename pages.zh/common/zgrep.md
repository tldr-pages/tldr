# zgrep

> 在压缩文件中从文件中 grep 文本模式（等价于 `grep -Z`）。
> 更多信息：<https://manned.org/zgrep>。

- 在压缩文件中 grep 一个模式（区分大小写）：

`zgrep {{模式}} {{路径/到/压缩/文件}}`

- 打印每个匹配项前后各 3 行的上下文（[C]ontent）、[B]efore 或 [A]fter：

`zgrep {{--context|--before-context|--after-context}} 3 {{模式}} {{路径/到/压缩/文件}}`

- 在压缩文件中 grep 一个模式（不区分大小写）：

`zgrep {{[-i|--ignore-case]}} {{模式}} {{路径/到/压缩/文件}}`

- 输出包含匹配模式的行数：

`zgrep {{[-c|--count]}} {{模式}} {{路径/到/压缩/文件}}`

- 显示不包含该模式的行（反转搜索功能）：

`zgrep {{[-v|--invert-match]}} {{模式}} {{路径/到/压缩/文件}}`

- 在压缩文件中为多个模式执行 grep：

`zgrep {{[-e|--regexp]}} "{{模式_1}}" {{[-e|--regexp]}} "{{模式_2}}" {{路径/到/压缩/文件}}`

- 使用扩展的正则表达式（支持 `?`、`+`、`{}`、`()` 和 `|`）：

`zgrep {{[-E|--extended-regexp]}} {{正则表达式}} {{路径/到/文件}}`
