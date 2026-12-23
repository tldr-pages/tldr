# wget

> 从网络上下载文件。
> 支持 HTTP，HTTPS 和 FTP。
> 另请参阅：`wcurl`, `curl`。
> 更多信息：<https://www.gnu.org/software/wget/manual/wget.html>。

- 将该 URL 的内容下载到文件中（在这个例子中文件名为 "foo"）：

`wget {{https://example.com/foo}}`

- 将该 URL 的内容下载到指定文件中：

`wget {{[-O|--output-document]}} {{路径/到/文件}} {{https://example.com/foo}}`

- 下载单个网页及其所有资源（脚本、样式表、图片等），每次请求间隔 3 秒：

`wget {{[-pkw|--page-requisites --convert-links --wait]}} 3 {{https://example.com/some_page.html}}`

- 下载目录及其子目录中列出的所有文件（不下载网页内嵌元素）：

`wget {{[-mnp|--mirror --no-parent]}} {{https://example.com/some_path/}}`

- 限制下载速度和连接重试次数：

`wget --limit-rate {{300k}} {{[-t|--tries]}} {{100}} {{https://example.com/some_path/}}`

- 使用基本身份验证从 HTTP 服务器下载文件（这些选项也适用于 FTP）：

`wget --user {{用户名}} --password {{密码}} {{https://example.com}}`

- 继续一个未完成的下载任务：

`wget {{[-c|--continue]}} {{https://example.com}}`

- 读取文本文件中的所有 URL，将对应内容下载到指定目录：

`wget {{[-P|--directory-prefix]}} {{路径/到/目录}} {{[-i|--input-file]}} {{路径/到/URLs.txt}}`
