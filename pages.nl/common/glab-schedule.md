# glab schedule

> Beheer schema's van GitLab CI/CD-pipelines.
> Meer informatie: <https://gitlab.com/gitlab-org/cli/-/blob/main/docs/source/schedule/_index.md>.

- Toon pipelineschema's van de huidige repository:

`glab schedule list`

- Toon pipelineschema's van een specifieke repository:

`glab schedule list {{[-R|--repo]}} {{eigenaar}}/{{repository}}`

- Maak een nieuw pipelineschema aan:

`glab schedule create --cron "{{cron_patroon}}" --description "{{beschrijving}}" --ref "{{branch}}"`

- Maak een pipelineschema aan met variabelen:

`glab schedule create --cron "{{cron_patroon}}" --description "{{beschrijving}}" --ref "{{branch}}" --variable "{{sleutel}}:{{waarde}}"`

- Start een pipelineschema direct:

`glab schedule run {{schedule_id}}`

- Werk het cron-interval van een pipelineschema bij:

`glab schedule update {{schedule_id}} --cron "{{cron_patroon}}"`

- Schakel een pipelineschema in of uit:

`glab schedule update {{schedule_id}} --active={{true|false}}`

- Verwijder een pipelineschema:

`glab schedule delete {{schedule_id}}`
