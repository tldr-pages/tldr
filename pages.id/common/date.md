# date

> Atur atau tampilkan tanggal sistem.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/date-invocation.html>.

- Tampilkan tanggal saat ini menggunakan format locale bawaan:

`date +%c`

- Tampilkan tanggal saat ini dalam zona waktu UTC, menggunakan format ISO 8601:

`date {{[-u|--utc]}} +%Y-%m-%dT%H:%M:%SZ`

- Tampilkan tanggal saat ini sebagai timestamp Unix (jumlah detik sejak epoch Unix):

`date +%s`

- Ubah tanggal yang dinyatakan sebagai timestamp Unix ke format bawaan:

`date {{[-d|--date]}} @{{1473305798}}`

- Ubah tanggal tertentu ke format timestamp Unix:

`date {{[-d|--date]}} "{{2018-09-01 00:00}}" +%s {{[-u|--utc]}}`

- Tampilkan tanggal saat ini menggunakan format RFC-3339 (`YYYY-MM-DD hh:mm:ss+TZ`) dan tentukan tingkat presisinya:

`date --rfc-3339 {{date|seconds|ns}}`

- Atur tanggal saat ini menggunakan format `MMDDhhmmYYYY.ss` (`YYYY` dan `.ss` bersifat opsional):

`sudo date {{093023592021.59}}`

- Tampilkan nomor minggu ISO saat ini:

`date +%V`
