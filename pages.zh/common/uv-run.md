# uv run

> 在项目环境中运行命令或脚本。
> 更多信息：<https://docs.astral.sh/uv/reference/cli/#uv-run>。

- 运行 Python 脚本：

`uv run {{path/to/script.py}}`

- 运行 Python 模块：

`uv run {{[-m|--module]}} {{module_name}}`

- 临时安装额外的包并运行命令：

`uv run {{[-w|--with]}} {{package}} {{command}}`

- 使用依赖文件中列出的包运行脚本：

`uv run --with-requirements {{path/to/requirements.txt}} {{path/to/script.py}}`

- 在新的隔离环境中运行脚本，不复用现有的项目环境：

`uv run --isolated {{path/to/script.py}}`

- 跳过环境同步，直接运行命令：

`uv run --no-sync {{command}}`
