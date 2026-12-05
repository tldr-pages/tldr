# brew info

> عرض معلومات حول تثبيت Homebrew والصيغ (formulae).
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#info-abv-options-formulacask->.

- عرض إحصائيات تثبيت Homebrew:

`brew info`

- عرض مزيد من المعلومات حول صيغة أو حزمة تطبيق:

`brew info {{formula|cask}}`

- عرض معلومات مفصلة حول صيغة أو حزمة تطبيق:

`brew info {{[-v|--verbose]}} {{formula|cask}}`

- عرض معلومات حول صيغة أو حزمة تطبيق بصيغة JSON:

`brew info --json {{formula|cask}}`

- طباعة بيانات JSON للصيغ المثبتة حالياً:

`brew info --json --installed`

- عرض المساعدة:

`brew info {{[-h|--help]}}`
