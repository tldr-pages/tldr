# jq

> Pemroses JSON yang menggunakan bahasa khusus domain (DSL).
> Informasi lebih lanjut: <https://jqlang.org/manual/>.

- Jalankan ekspresi tertentu hanya menggunakan biner `jq` (cetak keluaran JSON yang berwarna dan terformat):

`jq '.' {{path/to/file.json}}`

- Jalankan skrip tertentu:

`{{cat path/to/file.json}} | jq {{[-f|--from-file]}} {{path/to/script.jq}}`

- Teruskan argumen tertentu:

`{{cat path/to/file.json}} | jq {{--arg "name1" "value1" --arg "name2" "value2" ...}} '{{. + $ARGS.named}}'`

- Buat objek JSON baru melalui objek JSON lama dari beberapa berkas:

`{{cat path/to/multiple_json_file_*.json}} | jq '{{{newKey1: .key1, newKey2: .key2.nestedKey, ...}}}'`

- Cetak item array tertentu:

`{{cat path/to/file.json}} | jq '{{.[index1], .[index2], ...}}'`

- Cetak semua nilai array/objek:

`{{cat path/to/file.json}} | jq '.[]'`

- Cetak objek dengan filter 2 kondisi dalam array:

`{{cat path/to/file.json}} | jq '.[] | select((.key1=="value1") and .key2=="value2")'`

- Tambah/hapus kunci tertentu:

`{{cat path/to/file.json}} | jq '. {{+|-}} {{{"key1": "value1", "key2": "value2", ...}}}'`
