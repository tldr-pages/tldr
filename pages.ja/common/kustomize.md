# kustomize

> Kubernetes 向けにリソースを簡単にデプロイする。
> 詳細情報: <https://github.com/kubernetes-sigs/kustomize/blob/master/site/content/en/docs/Reference/CLI/_index.md>。

- リソースと名前空間を持つ kustomization ファイルを作成する:

`kustomize create --resources {{deployment.yaml,service.yaml}} --namespace {{staging}}`

- kustomization ファイルをビルドし、`kubectl` でデプロイする:

`kustomize build . | kubectl apply {{[-f|--filename]}} -`

- kustomization ファイルにイメージを設定する:

`kustomize edit set image {{busybox=alpine:3.6}}`

- kustomization ファイルに追加するため、現在のディレクトリで Kubernetes リソースを検索する:

`kustomize create --autodetect`
