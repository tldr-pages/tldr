# android

> Create, build, run and inspect Android apps.
> More information: <https://developer.android.com/tools/agents/android-cli/commands>.

- Create a new project in a directory from the default template:

`android create --name="{{My App}}" --output={{path/to/directory}}`

- Install Android SDK packages:

`android sdk install {{platform-tools platforms/android-34 ...}}`

- List available virtual devices:

`android emulator list`

- Start a virtual device without a window:

`android emulator start --headless {{device_name}}`

- Build, install and launch the `debug` variant of a Gradle module in the current project:

`android run {{:app}}`

- Install and launch an APK on a specific device:

`android run --device={{emulator-5554}} --apks={{path/to/app.apk}}`

- Save a screenshot of the connected device:

`android screen capture --output={{path/to/screenshot.png}}`

- Search the Android documentation:

`android docs search "{{query}}"`
