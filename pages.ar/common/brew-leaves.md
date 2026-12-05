# brew leaves

> عرض الصيغ (formulae) المثبتة التي ليست اعتماديات لصيغة أو حزمة تطبيق (cask) أخرى مثبتة.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#leaves---installed-on-request---installed-as-dependency>.

- عرض الصيغ المثبتة التي لا تعتمد عليها صيغ أو حزم تطبيقات أخرى مثبتة:

`brew leaves`

- عرض الصيغ الجذرية التي تم تثبيتها يدوياً فقط:

`brew leaves {{[-r|--installed-on-request]}}`

- عرض الصيغ الجذرية التي تم تثبيتها كاعتماديات فقط:

`brew leaves {{[-p|--installed-as-dependency]}}`

- عرض المساعدة:

`brew leaves {{[-h|--help]}}`
