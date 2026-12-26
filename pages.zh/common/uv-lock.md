# uv lock

> 更新项目的锁文件。
> 更多信息：<https://docs.astral.sh/uv/reference/cli/#uv-lock>。

- 创建或更新项目的锁文件：

`uv lock`

- 检查锁文件是否为最新，不修改文件：

`uv lock --check`

- 仅检查锁文件是否存在，不检查其内容是否为最新：

`uv lock --check-exists`

- 预览锁定结果，不写入锁文件：

`uv lock --dry-run`

- 为指定的 Python 脚本生成锁文件：

`uv lock --script {{path/to/script.py}}`

- 将所有包升级到最新的兼容版本：

`uv lock --upgrade`

- 仅升级指定的包：

`uv lock --upgrade-package {{package1}} --upgrade-package {{package2}}`
