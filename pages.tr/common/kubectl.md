# kubectl

> Kubernetes kümelerinde komut çalıştır.
> `run` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://kubernetes.io/docs/reference/kubectl/>.

- Bir kaynak hakkındaki bilgileri daha fazla ayrıntıyla listele:

`kubectl get {{pods|service|deployment|ingress|...}} {{[-o|--output]}} wide`

- Belirtilen pod'u `unhealthy` etiketi ve `true` değeriyle güncelle:

`kubectl label pods {{isim}} unhealthy=true`

- Farklı türlerdeki tüm kaynakları listele:

`kubectl get all`

- Düğümlerin ya da pod'ların kaynak (CPU/Bellek/Depolama) kullanımını göster:

`kubectl top {{pods|nodes}}`

- Kontrol düzleminin (master) ve küme servislerinin adreslerini yazdır:

`kubectl cluster-info`

- Belirli bir alanın açıklamasını göster:

`kubectl explain {{pods.spec.containers}}`

- Bir pod'daki ya da belirtilen kaynaktaki bir konteynerin günlüklerini yazdır:

`kubectl logs {{pod_ismi}}`

- Var olan bir pod'da komut çalıştır:

`kubectl exec {{pod_ismi}} -- {{ls /}}`
