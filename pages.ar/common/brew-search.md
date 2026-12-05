# brew search

> البحث عن حزم التطبيقات (casks) والصيغ (formulae).
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#search--s-options-textregex->.

- البحث عن حزم التطبيقات والصيغ باستخدام كلمة مفتاحية:

`brew search {{كلمة_مفتاحية}}`

- البحث عن حزم التطبيقات والصيغ باستخدام تعبير نمطي (`regex`):

`brew search /{{regex}}/`

- تفعيل البحث في الأوصاف:

`brew search --desc {{كلمة_مفتاحية}}`

- البحث عن الصيغ فقط:

`brew search --formula {{كلمة_مفتاحية}}`

- البحث عن حزم التطبيقات فقط:

`brew search --cask {{كلمة_مفتاحية}}`
