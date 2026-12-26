# hyperfine

> Komutların çalışma sürelerini ölçer ve karşılaştırır.
> Daha fazla bilgi için: <https://manned.org/hyperfine>.

- Komutu en az 10 kez çalıştırarak temel bir performans ölçümü yap:

`hyperfine '{{make}}'`

- İki komutun performansını karşılaştır:

`hyperfine '{{make target1}}' '{{make target2}}'`

- En az kaç ölçüm yapılacağını belirle:

`hyperfine {{[-m|--min-runs]}} {{7}} '{{make}}'`

- Ölçümden önce ısınma turları çalıştır:

`hyperfine {{[-w|--warmup]}} {{5}} '{{make}}'`

- Her ölçümden önce bir hazırlık komutu çalıştır (örneğin önbellekleri temizlemek için):

`hyperfine {{[-p|--prepare]}} '{{make clean}}' '{{make}}'`

- Tek bir parametrenin farklı değerleri için performansı ölç:

`hyperfine {{[-p|--prepare]}} '{{make clean}}' {{[-P|--parameter-scan]}} {{num_threads}} {{1}} {{10}} '{{make --jobs {num_threads}}}'`
