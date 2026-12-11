# javac

> Java uygulama derleyicisi.
> Daha fazla bilgi için: <https://docs.oracle.com/en/java/javase/25/docs/specs/man/javac.html>.

- Bir `.java` dosyasını derle:

`javac {{yol/dosya.java}}`

- Birden fazla `.java` dosyasını derle:

`javac {{yol/dosya1.java yol/dosya2.java ...}}`

- Geçerli dizindeki tüm `.java` dosyalarını derle:

`javac {{*.java}}`

- Bir `.java` dosyasını derle ve oluşan sınıf dosyasını belirli bir dizine koy:

`javac -d {{yol/dizin}} {{yol/dosya.java}}`
