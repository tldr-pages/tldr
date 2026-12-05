# brew reinstall

> إلغاء تثبيت صيغة (formula) أو حزمة تطبيق (cask) ثم إعادة تثبيتها باستخدام نفس الخيارات التي ثُبّتت بها في الأصل.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#reinstall-options-formulacask->.

- إعادة تثبيت صيغة أو حزمة تطبيق:

`brew reinstall {{formula|cask}}`

- إعادة تثبيت صيغة أو حزمة تطبيق وعرض خطوات التحقق وما بعد التثبيت:

`brew reinstall {{[-v|--verbose]}} {{formula|cask}}`

- تقليل المخرجات وجعلها أكثر هدوءاً:

`brew reinstall {{[-q|--quiet]}} {{formula|cask}}`

- عرض المساعدة:

`brew reinstall {{[-h|--help]}}`
