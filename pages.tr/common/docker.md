# docker

> Docker konteyner ve imgelerini yönetir.
> `container`, `image` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://docs.docker.com/reference/cli/docker/>.

- Tüm (çalışan veya duran) Docker konteynerlerini listele:

`docker {{[ps|container ls]}} {{[-a|--all]}}`

- Bir imgeden özel bir isimle konteyner başlat:

`docker {{[run|container run]}} --name {{konteyner_ismi}} {{imge}}`

- Varolan bir konteyneri başlat veya durdur:

`docker container {{start|stop}} {{konteyner_ismi}}`

- Bir Docker kaydından imge çek:

`docker {{[pull|image pull]}} {{imge}}`

- Halihazırda indirilmiş imgelerin listesini göster:

`docker {{[images|image ls]}}`

- Çalışan bir konteyner içinde Bourne kabuğu (`sh`) ile etkileşimli bir tty aç:

`docker {{[exec|container exec]}} {{[-it|--interactive --tty]}} {{konteyner_ismi}} {{sh}}`

- Durmuş konteynerleri sil:

`docker {{[rm|container rm]}} {{konteyner1 konteyner2 ...}}`

- Bir konteynerin kayıtlarını getir ve takip et:

`docker {{[logs|container logs]}} {{[-f|--follow]}} {{konteyner_ismi}}`
