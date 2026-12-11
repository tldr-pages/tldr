# black

> Python kodunu otomatik olarak biçimlendir.
> Ayrıca bakınız: `ruff`.
> Daha fazla bilgi için: <https://black.readthedocs.io/en/stable/usage_and_configuration/the_basics.html>.

- Bir dosyayı ya da bütün bir dizini otomatik olarak biçimlendir:

`black {{yol/dosya_veya_dizin}}`

- Metin olarak verilen kodu biçimlendir:

`black {{[-c|--code]}} "{{kod}}"`

- Bir dosya ya da dizin biçimlendirilseydi değişiklik olup olmayacağını göster:

`black --check {{yol/dosya_veya_dizin}}`

- Bir dosyanın ya da dizinin biçimlendirilmesini dene ve yapılacak değişiklikleri göster:

`black --diff {{yol/dosya_veya_dizin}}`

- Bir dosyayı ya da dizini otomatik olarak biçimlendir, `stderr`'e yalnızca hata mesajlarını yaz:

`black {{[-q|--quiet]}} {{yol/dosya_veya_dizin}}`

- Bir dosyayı ya da dizini tek tırnakları çift tırnağa çevirmeden otomatik olarak biçimlendir (geçiş kolaylığı içindir, yeni projelerde kullanmaktan kaçın):

`black {{[-S|--skip-string-normalization]}} {{yol/dosya_veya_dizin}}`
