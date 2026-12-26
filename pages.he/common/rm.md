# rm

> מחיקת קבצים או תיקיות.
> ראו גם: `rmdir`, `trash`.
> למידע נוסף: <https://www.gnu.org/software/coreutils/manual/html_node/rm-invocation.html>.

- מחיקת קבצים מסוימים:

`rm {{path/to/file1 path/to/file2 ...}}`

- מחיקת קבצים מסוימים תוך התעלמות מקבצים שאינם קיימים:

`rm {{[-f|--force]}} {{path/to/file1 path/to/file2 ...}}`

- מחיקת קבצים מסוימים עם בקשת אישור לפני כל מחיקה:

`rm {{[-i|--interactive]}} {{path/to/file1 path/to/file2 ...}}`

- מחיקת קבצים מסוימים והצגת מידע על כל מחיקה:

`rm {{[-v|--verbose]}} {{path/to/file1 path/to/file2 ...}}`

- מחיקה רקורסיבית של קבצים ותיקיות מסוימים:

`rm {{[-r|--recursive]}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- מחיקת תיקיות ריקות (נחשבת לשיטה הבטוחה):

`rm {{[-d|--dir]}} {{path/to/directory}}`
