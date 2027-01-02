# virtualenv

> 创建相互隔离的 Python 虚拟环境。
> 更多信息：<https://virtualenv.pypa.io/en/latest/reference/cli.html>。

- 创建新环境：

`virtualenv {{path/to/venv}}`

- 自定义命令提示符前缀：

`virtualenv --prompt {{prompt_prefix}} {{path/to/venv}}`

- 指定创建虚拟环境时使用的 Python 解释器：

`virtualenv {{[-p|--python]}} {{path/to/pythonbin}} {{path/to/venv}}`

- 激活虚拟环境：

`source {{path/to/venv}}/bin/activate`

- 退出虚拟环境：

`deactivate`
