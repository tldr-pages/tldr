# cradle deploy

> Beheer Cradle-deployments.
> Meer informatie: <https://cradlephp.github.io/docs/3.B.-Reference-Command-Line-Tools.html#deploy>.

- Deploy Cradle naar een server:

`cradle deploy production`

- Deploy statische assets naar Amazon S3:

`cradle deploy s3`

- Deploy statische assets inclusief de Yarn-map "components":

`cradle deploy s3 --include-yarn`

- Deploy statische assets inclusief de map "upload":

`cradle deploy s3 --include-upload`
