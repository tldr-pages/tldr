# brew deps

> عرض اعتماديات الصيغ (formulae) وحزم التطبيقات (casks).
> انظر أيضاً: `brew leaves`.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#deps-options-formulacask->.

- عرض اعتماديات صيغة:

`brew deps {{formula}}`

- عرض الاعتماديات المعلنة مباشرة في صيغة فقط:

`brew deps {{[-1|--direct]}} {{formula}}`

- عرض اعتماديات صيغة على شكل شجرة:

`brew deps --tree {{formula}}`

- عرض الاعتماديات المشتركة بين عدة صيغ:

`brew deps {{formula1 formula2 ...}}`

- عرض اعتماديات أي من الصيغ المحددة:

`brew deps --union {{formula1 formula2 ...}}`

- تضمين اعتماديات البناء وتمييزها في المخرجات:

`brew deps --include-build --annotate {{formula}}`

- عرض اعتماديات جميع الصيغ المثبتة:

`brew deps --installed`

- عرض المساعدة:

`brew deps {{[-h|--help]}}`
