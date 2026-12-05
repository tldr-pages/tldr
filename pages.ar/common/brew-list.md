# brew list

> عرض الصيغ (formulae) أو حزم التطبيقات (casks) المثبتة أو ملفاتها.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#list-ls-options-installed_formulainstalled_cask->.

- عرض جميع الصيغ وحزم التطبيقات المثبتة:

`brew {{[ls|list]}}`

- عرض الملفات التابعة لصيغة مثبتة:

`brew {{[ls|list]}} {{formula}}`

- عرض العناصر التابعة لحزمة تطبيق (cask):

`brew {{[ls|list]}} {{cask}}`

- عرض الصيغ فقط:

`brew {{[ls|list]}} --formula`

- عرض حزم التطبيقات فقط:

`brew {{[ls|list]}} --cask`

- عرض الصيغ المثبتة (pinned) فقط:

`brew {{[ls|list]}} --pinned`
