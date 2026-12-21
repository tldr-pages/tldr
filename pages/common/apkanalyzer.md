# apkanalyzer

> Analyze the contents of an Android APK file.
> More information: <https://developer.android.com/tools/apkanalyzer>.

- Print the merged manifest of an APK:

`apkanalyzer manifest print {{path/to/app.apk}}`

- Show the application ID of an APK:

`apkanalyzer manifest application-id {{path/to/app.apk}}`

- List the packages of the DEX code with their sizes:

`apkanalyzer dex packages {{path/to/app.apk}}`

- List the files contained in an APK with their sizes:

`apkanalyzer files list {{path/to/app.apk}}`
