# pio device

> PlatformIO cihazlarını yönet ve izle.
> Daha fazla bilgi için: <https://docs.platformio.org/en/latest/core/userguide/device/>.

- Kullanılabilir tüm seri portları listele:

`pio device list`

- Kullanılabilir tüm mantıksal cihazları listele:

`pio device list --logical`

- Etkileşimli bir cihaz izleyicisi başlat:

`pio device monitor`

- Etkileşimli bir cihaz izleyicisi başlat ve belirli bir portu dinle:

`pio device monitor {{[-p|--port]}} {{/dev/ttyUSBX}}`

- Etkileşimli bir cihaz izleyicisi başlat ve belirli bir baud hızını ayarla (varsayılan: 9600):

`pio device monitor {{[-b|--baud]}} {{57600}}`

- Etkileşimli bir cihaz izleyicisi başlat ve belirli bir EOL karakterini ayarla (varsayılan: `CRLF`):

`pio device monitor --eol {{CRLF|CR|LF}}`

- Etkileşimli cihaz izleyicisinin menüsüne git:

`<Ctrl t>`
