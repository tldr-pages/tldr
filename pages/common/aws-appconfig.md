# aws appconfig

> Create, manage, and deploy application configurations and feature flags using AWS AppConfig.
> More information: <https://docs.aws.amazon.com/cli/latest/reference/appconfig/>.

- Create an application:

`aws appconfig create-application --name {{application_name}}`

- List all applications:

`aws appconfig list-applications`

- Create an environment for an application:

`aws appconfig create-environment --application-id {{application_id}} --name {{environment_name}}`

- List all environments for an application:

`aws appconfig list-environments --application-id {{application_id}}`

- Create a configuration profile for an application:

`aws appconfig create-configuration-profile --application-id {{application_id}} --name {{profile_name}} --location-uri {{location_uri}}`

- List all configuration profiles for an application:

`aws appconfig list-configuration-profiles --application-id {{application_id}}`

- Start a deployment:

`aws appconfig start-deployment --application-id {{application_id}} --environment-id {{environment_id}} --deployment-strategy-id {{strategy_id}} --configuration-profile-id {{profile_id}} --configuration-version {{version}}`

- Stop an in-progress deployment:

`aws appconfig stop-deployment --application-id {{application_id}} --environment-id {{environment_id}} --deployment-number {{deployment_number}}`
