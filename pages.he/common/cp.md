# cp

> העתקת קבצים ותיקיות.
> למידע נוסף: <https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html>.

- העתקת קובץ למיקום אחר:

`cp {{path/to/source_file}} {{path/to/target_file}}`

- העתקת קובץ לתיקייה אחרת, תוך שמירה על שם הקובץ:

`cp {{path/to/source_file}} {{path/to/target_parent_directory}}`

- העתקה רקורסיבית של התוכן של תיקייה למיקום אחר (אם היעד קיים, התיקייה מועתקת לתוכו):

`cp {{[-r|--recursive]}} {{path/to/source_directory}} {{path/to/target_directory}}`

- העתקה רקורסיבית של תיקייה במצב מפורט (הצגת הקבצים בזמן ההעתקה), תוך שמירה על הרשאות, חותמות זמן וקישורים סמליים:

`cp {{[-vra|--verbose --recursive --archive]}} {{path/to/source_directory}} {{path/to/target_directory}}`

- העתקת מספר קבצים בבת אחת לתיקייה:

`cp {{[-t|--target-directory]}} {{path/to/destination_directory}} {{path/to/file1 path/to/file2 ...}}`

- העתקת כל הקבצים עם סיומת מסוימת למיקום אחר, במצב אינטראקטיבי (בקשת אישור לפני דריסה):

`cp {{[-i|--interactive]}} {{*.ext}} {{path/to/target_directory}}`

- מעקב אחר קישורים סמליים לפני ההעתקה:

`cp {{[-L|--dereference]}} {{link}} {{path/to/target_directory}}`

- שימוש בנתיב של קובצי המקור כפי שניתן בשורת הפקודה, ויצירת תיקיות ביניים חסרות בזמן ההעתקה:

`cp --parents {{source/path/to/file}} {{path/to/target_directory}}`
