# git commit

> ביצוע commit לקבצים במאגר.
> למידע נוסף: <https://git-scm.com/docs/git-commit>.

- פתיחת עורך לכתיבת הודעה וביצוע commit במאגר לקבצים שהוכנו:

`git commit`

- ביצוע commit לקבצים שהוכנו במאגר עם ההודעה שצוינה:

`git commit {{[-m|--message]}} "{{message}}"`

- ביצוע commit לקבצים שהוכנו עם הודעה שנקראת מקובץ:

`git commit {{[-F|--file]}} {{path/to/commit_message_file}}`

- הוספה אוטומטית של כל הקבצים ששונו ונמחקו לאזור ההכנה וביצוע commit:

`git commit {{[-a|--all]}} {{[-m|--message]}} "{{message}}"`

- ביצוע commit לקבצים שהוכנו וחתימה עליהם באמצעות מפתח ה-GPG שצוין (או המפתח שמוגדר בקובץ התצורה אם לא צוין `key_id`):

`git commit {{[-S|--gpg-sign=]}}{{key_id}} {{[-m|--message]}} "{{message}}"`

- עדכון ה-commit האחרון על ידי הוספת השינויים המוכנים כרגע, שינוי ה-hash של ה-commit ופתיחת עורך לשינוי ההודעה:

`git commit --amend`

- ביצוע commit לקבצים מסוימים בלבד (שכבר הוכנו):

`git commit {{path/to/file1 path/to/file2 ...}}`

- יצירת commit עם ההודעה והתיאור שצוינו:

`git commit {{[-m|--message]}} "{{message}}" {{[-m|--message]}} "{{description}}"`
