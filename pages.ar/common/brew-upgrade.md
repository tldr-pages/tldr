# brew upgrade

> ترقية الصيغ (formulae) وحزم التطبيقات (casks) القديمة.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#upgrade-options-installed_formulainstalled_cask->.

- ترقية جميع حزم التطبيقات والصيغ القديمة:

`brew upgrade`

- ترقية صيغة أو حزمة تطبيق محددة:

`brew upgrade {{formula|cask}}`

- محاكاة الترقية وطباعة ما سيتم ترقيته:

`brew upgrade {{[-n|--dry-run]}}`

- ترقية جميع الحزم القديمة دون طلب التأكيد:

`brew upgrade {{[-y|--yes]}}`
