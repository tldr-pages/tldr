# brew services

> إدارة الخدمات في الخلفية باستخدام `launchctl` على macOS أو `systemctl` على Linux.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#services-subcommand>.

- عرض جميع الخدمات المدارة للمستخدم الحالي:

`brew services`

- عرض مزيد من المعلومات حول جميع الخدمات المدارة:

`brew services info --all`

- بدء خدمة فوراً وتسجيلها لتعمل عند تسجيل الدخول (أو الإقلاع):

`brew services start {{formula}}`

- إيقاف الخدمة فوراً وإلغاء تسجيلها من العمل عند تسجيل الدخول (أو الإقلاع):

`brew services stop {{formula}}`

- إيقاف الخدمة (إذا لزم الأمر) وبدؤها فوراً وتسجيلها لتعمل عند تسجيل الدخول (أو الإقلاع):

`brew services restart {{formula}}`

- إزالة جميع الخدمات غير المستخدمة:

`brew services cleanup`
