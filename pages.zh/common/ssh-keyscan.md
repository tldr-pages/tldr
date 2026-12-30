# ssh-keyscan

> 获取远程主机的 SSH 公钥。
> 更多信息：<https://man.openbsd.org/ssh-keyscan>。

- 获取远程主机的所有 SSH 公钥：

`ssh-keyscan {{主机名}}`

- 从远程主机的特定端口获取其所有 SSH 公钥：

`ssh-keyscan -p {{端口}} {{主机名}}`

- 获取远程主机上特定类型的 SSH 公钥：

`ssh-keyscan -t {{rsa,dsa,ecdsa,ed25519}} {{主机名}}`

- 获取远程主机上的所有 SSH 公钥，并将主机名 Hash 化后追加写入 `known_hosts` 文件：

`ssh-keyscan -H {{主机名}} >> ~/.ssh/known_hosts`
