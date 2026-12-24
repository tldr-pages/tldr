# kustomize

> Deploy eenvoudig resources voor Kubernetes.
> Meer informatie: <https://github.com/kubernetes-sigs/kustomize/blob/master/site/content/en/docs/Reference/CLI/_index.md>.

- Maak een kustomization-bestand aan met resources en namespace:

`kustomize create --resources {{deployment.yaml,service.yaml}} --namespace {{staging}}`

- Bouw een kustomization-bestand en deploy het met `kubectl`:

`kustomize build . | kubectl apply {{[-f|--filename]}} -`

- Stel een image in het kustomization-bestand in:

`kustomize edit set image {{busybox=alpine:3.6}}`

- Zoek in de huidige map naar Kubernetes-resources om aan het kustomization-bestand toe te voegen:

`kustomize create --autodetect`
