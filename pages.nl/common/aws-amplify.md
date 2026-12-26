# aws amplify

> Ontwikkelplatform voor het bouwen van veilige, schaalbare mobiele en webapplicaties.
> Meer informatie: <https://docs.aws.amazon.com/cli/latest/reference/amplify/>.

- Maak een nieuwe Amplify-app aan:

`aws amplify create-app --name {{app_naam}} --description {{beschrijving}} --repository {{repo_url}} --platform {{platform}} --environment-variables {{omgevingsvariabelen}} --tags {{tags}}`

- Verwijder een bestaande Amplify-app:

`aws amplify delete-app --app-id {{app_id}}`

- Toon details van een specifieke Amplify-app:

`aws amplify get-app --app-id {{app_id}}`

- Toon alle Amplify-apps:

`aws amplify list-apps`

- Werk de instellingen van een Amplify-app bij:

`aws amplify update-app --app-id {{app_id}} --name {{nieuwe_naam}} --description {{nieuwe_beschrijving}} --repository {{nieuwe_repo_url}} --environment-variables {{nieuwe_omgevingsvariabelen}} --tags {{nieuwe_tags}}`

- Voeg een nieuwe backend-omgeving toe aan een Amplify-app:

`aws amplify create-backend-environment --app-id {{app_id}} --environment-name {{omgeving_naam}} --deployment-artifacts {{artifacts}}`

- Verwijder een backend-omgeving uit een Amplify-app:

`aws amplify delete-backend-environment --app-id {{app_id}} --environment-name {{omgeving_naam}}`

- Toon alle backend-omgevingen in een Amplify-app:

`aws amplify list-backend-environments --app-id {{app_id}}`
