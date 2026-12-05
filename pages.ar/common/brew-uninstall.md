# brew uninstall

> إلغاء تثبيت صيغة (formula) أو حزمة تطبيق (cask) في Homebrew.
> استخدم `brew autoremove` بعد ذلك لإزالة الاعتماديات غير المستخدمة.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#uninstall-remove-rm-options-installed_formulainstalled_cask->.

- إلغاء تثبيت صيغة أو حزمة تطبيق:

`brew {{[rm|uninstall]}} {{formula|cask}}`

- إلغاء تثبيت حزمة تطبيق وإزالة جميع الملفات المرتبطة بها:

`brew {{[rm|uninstall]}} --zap {{cask}}`
