# gradle

> Açık kaynaklı bir derleme otomasyonu sistemi.
> Daha fazla bilgi için: <https://manned.org/gradle>.

- Bir paketi derle:

`gradle build`

- Test görevini hariç tut:

`gradle build {{[-x|--exclude-task]}} test`

- Derleme sırasında Gradle'ın ağa erişmesini engellemek için çevrimdışı kipte çalıştır:

`gradle build --offline`

- Derleme dizinini temizle:

`gradle clean`

- Yayın (release) kipinde bir Android paketi (APK) derle:

`gradle assembleRelease`

- Ana görevleri listele:

`gradle tasks`

- Tüm görevleri listele:

`gradle tasks --all`
