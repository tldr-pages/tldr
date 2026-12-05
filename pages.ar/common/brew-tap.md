# brew tap

> إضافة مستودع صيغ Homebrew. إذا لم يتم تمرير وسائط، يتم عرض جميع مستودعات Homebrew المثبتة.
> لمزيد من التفاصيل: <https://docs.brew.sh/Manpage#tap-options-userrepo-url>.

- عرض مستودعات Homebrew (taps) المثبتة:

`brew tap`

- إضافة مستودع Git مستضاف على GitHub:

`brew tap {{github_username}}/{{github_repository_name}}`

- إضافة مستودع Git مستضاف خارج GitHub:

`brew tap {{username}}/{{repository_name}} {{git_clone_url}}`

- إضافة مستودع مستضاف على GitLab:

`brew tap {{username}}/{{repository_name}} https://gitlab.com/{{username}}/{{repository_name}}.git`

- عرض المساعدة:

`brew tap {{[-h|--help]}}`
