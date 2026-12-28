# addcomputer.py

> 向域中添加计算机账户。
> Impacket 套件的一部分。
> 更多信息：<https://github.com/fortra/impacket>。

- 使用指定名称和密码添加计算机：

`addcomputer.py -computer-name {{计算机名$}} -computer-pass {{计算机密码}} {{域}}/{{用户名}}:{{密码}}`

- 仅为现有计算机设置新密码：

`addcomputer.py -no-add -computer-name {{计算机名$}} -computer-pass {{计算机密码}} {{域}}/{{用户名}}:{{密码}}`

- 删除现有的计算机账户：

`addcomputer.py -delete -computer-name {{计算机名$}} {{域}}/{{用户名}}:{{密码}}`

- 使用 Kerberos 身份验证添加计算机：

`addcomputer.py -k -no-pass {{域}}/{{用户名}}@{{主机名}}`

- 通过 LDAPS（636 端口）而非 SAMR（445 端口）添加计算机：

`addcomputer.py -method LDAPS -port 636 {{域}}/{{用户名}}:{{密码}}`

- 当存在多个域控制器时指定确切的域控制器：

`addcomputer.py -dc-host {{主机名}} {{域}}/{{用户名}}:{{密码}}`
