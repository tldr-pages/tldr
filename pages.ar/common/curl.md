# curl

> نقل البيانات من خادم أو إليه.
> يدعم معظم البروتوكولات، بما فيها HTTP وHTTPS وFTP وSCP وغيرها.
> انظر أيضًا: `wcurl`, `wget`.
> لمزيد من التفاصيل: <https://curl.se/docs/manpage.html>.

- تنفيذ طلب HTTP GET وطباعة محتوى الاستجابة في `stdout`:

`curl {{https://example.com}}`

- إرسال طلب HTTP GET مع اتباع عمليات إعادة التوجيه `3xx`، وعرض Headers الاستجابة ومحتواها في `stdout`:

`curl {{[-L|--location]}} {{[-D|--dump-header]}} - {{https://example.com}}`

- تنزيل ملف وحفظه باسم الملف الموجود في الرابط:

`curl {{[-O|--remote-name]}} {{https://example.com/filename.zip}}`

- إرسال بيانات نموذج مُرمَّزة (طلب POST من نوع `application/x-www-form-urlencoded`). استخدم `--data @file_name` أو `--data @'-'` للقراءة من `stdin`:

`curl {{[-X|--request]}} POST {{[-d|--data]}} '{{name=bob}}' {{http://example.com/form}}`

- إرسال طلب بترويسة إضافية وبطريقة HTTP مخصصة عبر وكيل (مثل BurpSuite)، مع تجاهل الشهادات الموقّعة ذاتيًا غير الآمنة:

`curl {{[-k|--insecure]}} {{[-x|--proxy]}} {{http://127.0.0.1:8080}} {{[-H|--header]}} '{{Authorization: Bearer token}}' {{[-X|--request]}} {{GET|PUT|POST|DELETE|PATCH|...}} {{https://example.com}}`

- إرسال بيانات بصيغة JSON مع تحديد Header `Content-Type` المناسب:

`curl {{[-d|--data]}} '{{{"name":"bob"}}}' {{[-H|--header]}} '{{Content-Type: application/json}}' {{http://example.com/users/1234}}`

- تمرير شهادة العميل ومفتاحه الخاص مع الطلب، مع تخطي التحقق من الشهادة:

`curl {{[-E|--cert]}} {{client.pem}} --key {{key.pem}} {{[-k|--insecure]}} {{https://example.com}}`

- توجيه اسم نطاق إلى عنوان IP مخصص مع إظهار التفاصيل (يشبه تعديل الملف `/etc/hosts` لتحليل DNS مخصص):

`curl {{[-v|--verbose]}} --resolve {{example.com}}:{{80}}:{{127.0.0.1}} {{http://example.com}}`
