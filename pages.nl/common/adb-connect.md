# adb connect

> Verbind draadloos met een Android-apparaat.
> Meer informatie: <https://developer.android.com/tools/adb>.

- Koppel met een Android-apparaat (het adres en de koppelcode zijn te vinden in de ontwikkelaarsopties):

`adb pair {{ip_adres}}:{{poort}}`

- Verbind met een Android-apparaat (de poort verschilt van die bij het koppelen):

`adb connect {{ip_adres}}:{{poort}}`

- Verbreek de verbinding met een apparaat:

`adb disconnect {{ip_adres}}:{{poort}}`
