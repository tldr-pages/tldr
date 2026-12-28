# hdfs

> Manage the Hadoop Distributed File System (HDFS).
> Some subcommands such as `dfs` have their own usage documentation.
> More information: <https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HDFSCommands.html>.

- View documentation for filesystem commands:

`tldr hdfs dfs`

- Check the health of the filesystem under a path:

`hdfs fsck {{path/to/directory}}`

- Display filesystem statistics and DataNode information (requires HDFS superuser privileges):

`hdfs dfsadmin -report`

- Display the value of a configuration key:

`hdfs getconf -confKey {{configuration_key}}`

- Display whether the NameNode is in safe mode:

`hdfs dfsadmin -safemode get`

- Display version:

`hdfs version`
