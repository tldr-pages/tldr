# systemctl

> systemd அமைப்பையும் சேவை மேலாளரையும் கட்டுப்படுத்து.
> `disable`, `status`, `reboot` போன்ற சிலச் சார்கட்டளைகளுக்குத் தனித்தனி பயன்பாட்டு ஆவணங்கள் உள்ளன.
> மேலும் விவரத்திற்கு: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html>.

- இயங்கும் அனைத்து சேவைகளையும் காட்டு:

`systemctl status`

- தோல்வியடைந்த அலகுகளைப் பட்டியலிடு:

`systemctl --failed`

- ஒரு சேவையைத் தொடங்கு/நிறுத்து/மறுதொடக்கம் செய்/மீளேற்று/நிலையைக் காட்டு:

`systemctl {{start|stop|restart|reload|status}} {{அலகு}}`

- கணினி தொடங்கும்போது ஒரு அலகு தானாகத் தொடங்குவதை இயக்கு/முடக்கு:

`systemctl {{enable|disable}} {{அலகு}}`

- systemd-ஐ மீளேற்றி, புதிய அல்லது மாற்றப்பட்ட அலகுகளைத் தேடு:

`systemctl daemon-reload`

- ஒரு அலகு இயக்கத்தில் உள்ளதா/இயக்கப்பட்டுள்ளதா/தோல்வியடைந்ததா எனச் சரிபார்:

`systemctl {{is-active|is-enabled|is-failed}} {{அலகு}}`

- service/socket/automount அலகுகளை இயங்கும்/தோல்வியடைந்த நிலையின்படி வடிகட்டிப் பட்டியலிடு:

`systemctl list-units {{[-t|--type]}} {{service|socket|automount|...}} --state {{failed|running}}`

- ஒரு அலகுக் கோப்பின் உள்ளடக்கத்தையும் முழுப் பாதையையும் காட்டு அல்லது அதைத் திருத்து:

`systemctl {{cat|edit}} {{அலகு}}`
