# pytest

> 运行 Python 测试。
> 更多信息：<https://docs.pytest.org/en/latest/how-to/usage.html>。

- 运行指定文件中的测试：

`pytest {{路径/到/测试文件1.py 路径/到/测试文件2.py ...}}`

- 运行名称匹配指定关键词表达式的测试：

`pytest -k {{表达式}}`

- 在测试首次失败或出错时立即退出：

`pytest {{[-x|--exitfirst]}}`

- 运行匹配或排除指定标记的测试：

`pytest -m {{标记名1 and not 标记名2}}`

- 运行测试直到出现失败，并在下次运行时从上次失败的测试继续：

`pytest {{[--sw|--stepwise]}}`

- 运行测试且不捕获输出：

`pytest {{[-s|--capture=no]}}`

- 以更详细的模式运行测试，显示每个测试的名称：

`pytest {{[-v|--verbose]}}`
