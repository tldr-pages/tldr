# env

> Ortam değişkenlerini göster ya da bir programı değiştirilmiş bir ortamda çalıştır.
> Daha fazla bilgi için: <https://www.gnu.org/software/coreutils/manual/html_node/env-invocation.html>.

- Ortam değişkenlerini göster:

`env`

- Bir program çalıştır. Programın yolunu bulmak için genellikle betiklerin shebang (#!) satırında kullanılır:

`env {{program}}`

- Ortamı temizle ve bir program çalıştır:

`env {{[-i|--ignore-environment]}} {{program}}`

- Ortamdan bir değişkeni kaldır ve bir program çalıştır:

`env {{[-u|--unset]}} {{değişken}} {{program}}`

- Bir değişken ata ve bir program çalıştır:

`env {{değişken}}={{değer}} {{program}}`

- Bir veya daha fazla değişken ata ve bir program çalıştır:

`env {{değişken1=değer değişken2=değer değişken3=değer ...}} {{program}}`

- Bir programı farklı bir adla çalıştır:

`env {{[-a|--argv0]}} {{özel_isim}} {{program}}`
