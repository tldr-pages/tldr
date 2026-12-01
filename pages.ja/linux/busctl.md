# busctl

> D-Bus バスをイントロスペクトし監視する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>。

- サービス名でバス上のすべてのピアを表示する:

`busctl`

- バスサービス、プロセス、またはバスの所有者（パラメータ未指定時）のプロセス情報と認証情報を表示する:

`busctl status {{service|pid}}`

- 交換されているメッセージをダンプする。サービスが指定されていない場合は、バス上のすべてのメッセージを表示する:

`busctl monitor {{service1 service2 ...}}`

- 1つ以上のサービス（未指定の場合はすべてのサービス）のオブジェクトツリーを表示する:

`busctl tree {{service1 service2 ...}}`

- 指定したサービス上の指定したオブジェクトのインターフェース、メソッド、プロパティ、シグナルを表示する:

`busctl introspect {{service}} {{path/to/object}}`

- 1つ以上のオブジェクトプロパティの現在の値を取得する:

`busctl get-property {{service}} {{path/to/object}} {{interface_name}} {{property_name}}`

- メソッドを呼び出し、応答を表示する:

`busctl call {{service}} {{path/to/object}} {{interface_name}} {{method_name}}`
