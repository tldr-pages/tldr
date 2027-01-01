# go test

> 测试 Go 包（测试文件名必须以 `_test.go` 结尾）。
> 注意：`./...` 是 Go 工具链识别的包匹配模式，它匹配当前包以及当前目录下的所有子包。
> 更多信息：<https://pkg.go.dev/cmd/go#hdr-Testing_flags>。

- 测试当前目录中的包：

`go test`

- 测试当前目录中的包，并输出详细信息：

`go test -v`

- 测试当前目录及其所有子目录中的包：

`go test -v ./...`

- 测试当前目录中的包，并运行所有基准测试：

`go test -v -bench .`

- 测试当前目录中的包，并将每项基准测试的目标运行时间设为 50 秒：

`go test -v -bench . -benchtime 50s`

- 测试当前目录中的包，并统计代码覆盖率：

`go test -cover`
