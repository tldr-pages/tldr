# helmfile

> Helm リリースと関連する Kubernetes マニフェストを宣言し管理する。
> 詳細情報: <https://helmfile.readthedocs.io>。

- 必要な Helm プラグインをインストールする:

`helmfile init`

- クラスターに適用される変更をプレビューする:

`helmfile diff`

- `helmfile.yaml` で定義されたリリースをクラスターに適用する:

`helmfile apply`

- 必要に応じて強制的に再作成し、クラスターを望ましい状態に同期する:

`helmfile sync`

- 特定の環境向けにリリースを適用する:

`helmfile {{[-e|--environment]}} {{dev|production|staging}} apply`

- `helmfile.yaml` で定義されたすべてのリリースを破棄する:

`helmfile destroy`

- ヘルプを表示する:

`helmfile {{[-h|--help]}}`

- バージョンを表示する:

`helmfile version`
