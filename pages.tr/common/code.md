# code

> Platformlar arası çalışan ve genişletilebilen kod düzenleyici.
> Daha fazla bilgi için: <https://code.visualstudio.com/docs/configure/command-line>.

- Visual Studio Code'u başlat:

`code`

- Belirli dosyaları/dizinleri aç:

`code {{yol/dosya_veya_dizin1 yol/dosya_veya_dizin2 ...}}`

- Belirli iki dosyayı karşılaştır:

`code {{[-d|--diff]}} {{yol/dosya1}} {{yol/dosya2}}`

- Belirli dosyaları/dizinleri yeni bir pencerede aç:

`code {{[-n|--new-window]}} {{yol/dosya_veya_dizin1 yol/dosya_veya_dizin2 ...}}`

- Belirli bir eklentiyi kur/kaldır:

`code --{{install|uninstall}}-extension {{yayıncı.eklenti}}`

- Çalışan code penceresiyle ilgili tanılama ve işlem bilgilerini göster:

`code {{[-s|--status]}}`

- Kurulu eklentileri sürümleriyle birlikte yazdır:

`code --list-extensions --show-versions`

- Kullanıcı verilerini belirli bir dizinde saklayarak düzenleyiciyi süper kullanıcı (root) olarak başlat:

`sudo code --user-data-dir {{yol/dizin}}`
