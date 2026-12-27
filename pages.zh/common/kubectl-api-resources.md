# kubectl api-resources

> 列出服务器支持的 API 资源。
> 更多信息：<https://kubernetes.io/docs/reference/kubectl/generated/kubectl_api-resources/>。

- 列出支持的 API 资源：

`kubectl api-resources`

- 列出支持的 API 资源及其详细信息：

`kubectl api-resources {{[-o|--output]}} wide`

- 按指定列排序并列出支持的 API 资源：

`kubectl api-resources --sort-by {{name}}`

- 列出作用域为名字空间的 API 资源：

`kubectl api-resources --namespaced`

- 列出作用域为整个集群的 API 资源：

`kubectl api-resources --namespaced=false`

- 列出指定 API 组中受支持的资源：

`kubectl api-resources --api-group {{api_group}}`
