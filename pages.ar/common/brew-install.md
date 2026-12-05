# brew install

> تثبيت صيغة (formula) أو حزمة تطبيق (cask) في Homebrew.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#install-options-formulacask->.

- تثبيت صيغة أو حزمة تطبيق:

`brew install {{formula|cask}}`

- بناء وتثبيت صيغة من المصدر (ستظل الاعتماديات تُثبّت من الحزم الجاهزة):

`brew install {{[-s|--build-from-source]}} {{formula}}`

- محاكاة التثبيت، وتنزيل البيان (manifest)، وطباعة ما سيتم تثبيته:

`brew install {{[-n|--dry-run]}} {{formula|cask}}`
