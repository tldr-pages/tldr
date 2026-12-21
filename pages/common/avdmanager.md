# avdmanager

> Create and manage Android Virtual Devices (AVDs) from the Android SDK command line tools.
> More information: <https://developer.android.com/tools/avdmanager>.

- Create an AVD from a system image:

`avdmanager create avd --name {{avd_name}} --package {{system-images;android-34;google_apis;x86_64}}`

- Create an AVD for a specific device profile:

`avdmanager create avd --name {{avd_name}} --package {{system-images;android-34;google_apis;x86_64}} --device {{pixel_6}}`

- List all available AVDs:

`avdmanager list avd`

- List the available device profiles:

`avdmanager list device`

- Delete an AVD:

`avdmanager delete avd --name {{avd_name}}`
