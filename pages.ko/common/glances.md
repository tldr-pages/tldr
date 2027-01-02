# glances

> 크로스 플랫폼 시스템 모니터링 도구.
> 관련 항목: `htop`, `atop`, `top`, `btm`, `btop`.
> 더 많은 정보: <https://nicolargo.github.io/glances/>.

- 터미널에서 실행:

`glances`

- 웹 서버 모드에서 실행하여 브라우저에 결과를 표시:

`glances {{[-w|--webserver]}}`

- other Glances 클라이언트의 연결을 허용하려면 서버 모드에서 실행:

`glances {{[-s|--server]}}`

- Glances 서버에 연결:

`glances {{[-c|--client]}} {{호스트명}}`

- (웹) 서버 모드에서 비밀번호가 필요:

`glances {{[-s|--server]}} --password`

- 도움말 표시:

`glances {{[-h|--help]}}`
