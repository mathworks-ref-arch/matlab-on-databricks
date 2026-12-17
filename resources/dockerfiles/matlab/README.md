# Create MATLAB Container Image for Databricks

Use this guide to build and customize a Docker&reg; container for using the MATLAB&reg; desktop and its toolboxes in Databricks environments.

By default, the [Dockerfile](./Dockerfile) in this folder:

1. Builds a base image using [Databricksruntime/Standard:17.3-LTS (Docker Hub)](https://hub.docker.com/r/databricksruntime/standard/tags).
2. Installs MATLAB, MATLAB dependencies, and Database_Toolbox for R2026b.
3. Installs Python packages for [matlab-proxy](https://github.com/mathworks/matlab-proxy) & [matlabengine](https://github.com/mathworks/matlab-engine-for-python).
4. Downloads the [Databricks JDBC Driver](https://docs.databricks.com/aws/en/integrations/jdbc/) to `/drivers/jdbc`.

- Docker

## Build Instructions

### Get Sources

[Download the latest release (`matlab-on-databricks.zip`)](https://github.com/mathworks-ref-arch/matlab-on-databricks/releases/latest/download/matlab-on-databricks.zip) from GitHub&reg;,
then unzip it and navigate to the appropriate folder.

```bash
unzip matlab-on-databricks.zip
cd matlab-on-databricks/resources/dockerfiles/matlab
```

Alternatively, clone this repository and navigate to the appropriate folder.

```bash
git clone https://github.com/mathworks-ref-arch/matlab-on-databricks.git
cd matlab-on-databricks/resources/dockerfiles/matlab
```

### Build and Run Docker Image

Build container with a name and tag of your choice.

```bash
docker build -t matlab/databricks/desktop:R2026b-dbx17.3 .
```

Execute the following to test the built image locally:

```bash
docker run -it --rm -p 8888:8888 -u ubuntu --entrypoint /databricks/python3/bin/matlab-proxy-app matlab/databricks/desktop:R2026b-dbx17.3

# Click on the printed URL on the terminal to launch the MATLAB Desktop in your browser
```

## Customize the Image

By default, this [Dockerfile](../../../resources/dockerfiles/matlab/Dockerfile) installs the latest available MATLAB release as well as `Database_Toolbox`, but no other toolboxes or products, in the `/opt/matlab/${MATLAB_RELEASE}` folder.

Use the options below to customize your build.

### Customize MATLAB Release, MATLAB Product List, MATLAB Install Location, and License Server

The [Dockerfile](../../../resources/dockerfiles/matlab/Dockerfile) supports these Docker build-time variables:

| Argument Name | Default value | Description |
| --- | --- | --- |
| DATABRICKS_RUNTIME_VERSION | 17.3 | A valid LTS [Databricks Runtime Version](https://docs.databricks.com/aws/en/release-notes/runtime/). Also see [Databricks Runtime tags on Dockerhub](https://hub.docker.com/r/databricksruntime/standard/tags). |
| [MATLAB_RELEASE](#build-an-image-for-a-different-matlab-release) | R2026b | MATLAB release to install, for example, `R2024b`. |
| [MATLAB_UPDATE](#build-an-image-for-a-specific-matlab-update) | *unset* | The update to install for a given MATLAB release (for example, `U1` for update 1 of the specified `MATLAB_RELEASE`). To install the latest available update, leave this argument unset. For details, see [MATLAB Release Name (MathWorks)](https://www.mathworks.com/help/install/ug/mpminstall.html#mw_37e5e202-ecc6-4e61-9fa4-22b81f9931d3). |
| [MATLAB_PRODUCT_LIST](#build-an-image-with-a-specific-set-of-products) | MATLAB | Space-separated list of products to install, for example, `MATLAB Simulink Deep_Learning_Toolbox Fixed-Point_Designer`. For more information, see [MPM.md](https://github.com/mathworks-ref-arch/matlab-dockerfile/blob/main/MPM.md). |
| [MATLAB_INSTALL_LOCATION](#build-an-image-with-matlab-installed-to-a-specific-location) | /opt/matlab/R2026b | Path to install MATLAB. |
| [LICENSE_SERVER](#build-an-image-configured-to-use-a-license-server) | *unset* | Port and hostname of the machine that is running the network license manager, using the `port@hostname` syntax. For example: `27000@MyServerName`. |
| [PIP_INDEX_URL](#build-an-image-using-a-custom-pypi-index) | *unset* | Custom PyPI index URL for pip installs (e.g., an internal Artifactory). This value is only used during the build and is not stored in the final image. |
| [ADDITIONAL_PIP_PACKAGES](#build-an-image-with-additional-python-packages) | *unset* | Space-separated list of additional Python packages to install via pip. Supports version specifiers (e.g., `"numpy==2.1.3 pandas>=2.0"`). |
| [MW_CONTEXT_TAGS](#build-an-image-without-the-context-tag) | MATLAB:DATABRICKS:V1 | Context tag that identifies the image as MATLAB on Databricks when MATLAB is installed and used. To build the image without the tag, set this argument to an empty value. |
| MATLAB_JAVA_HOME | /usr/lib/jvm/zulu17-ca-amd64 | Path to the Java installation that MATLAB uses. The default is the Java 17 installation in the Databricks base image. The Databricks JDBC driver requires Java 11 or later. |

Use these arguments with the `docker build` command to customize your image.
Alternatively, you can change the default values for these arguments directly in the [Dockerfile](https://github.com/mathworks-ref-arch/matlab-on-databricks/blob/main/Dockerfile).

#### Build an Image for a Different MATLAB Release

You may need to have a number of combinations of MATLAB releases and Databricks runtime versions over time.
For example, to build an image for MATLAB R2024b, use this command.

```bash
docker build --build-arg MATLAB_RELEASE=R2024b -t matlab/databricks/desktop:r2024b-dbx17.3 .
```

> [!NOTE]
> The images do not include the Java® Runtime Environment (JRE) that ships with MATLAB. Instead, MATLAB is configured to use the Java 17 installation available in the Databricks base image. This can differ from the default `java` value specified in the image, which Databricks uses for Spark. To use a custom Java installation, set `MATLAB_JAVA_HOME`. To see which Java versions each MATLAB release supports, see [OpenJDK Compatibility with MATLAB (MathWorks)](https://www.mathworks.com/support/requirements/openjdk.html).

#### Build an Image for a Specific MATLAB Update

Each MATLAB release can have multiple updates (for example, update 1 or update 2). By default, the Dockerfile installs the latest available update for the specified release. To install a specific update, use the `MATLAB_UPDATE` build argument.

The value has the format `U<number>`, where `U0` refers to the base release with no updates applied. For details, see [MATLAB Release Name (MathWorks)](https://www.mathworks.com/help/install/ug/mpminstall.html#mw_37e5e202-ecc6-4e61-9fa4-22b81f9931d3) documentation.

#### Build an Image with a Specific Set of Products

For example, to build an image with MATLAB and Simulink&reg;, use this command.

```bash
docker build --build-arg MATLAB_PRODUCT_LIST='MATLAB Simulink' -t matlab/databricks/desktop:R2026b-dbx17.3 .
```

#### Build an Image with MATLAB Installed to a Specific Location

For example, to build an image with MATLAB installed at /opt/matlab, use this command.

```bash
docker build --build-arg MATLAB_INSTALL_LOCATION='/opt/matlab' -t matlab/databricks/desktop:R2026b-dbx17.3 .
```

#### Build an Image Configured to Use a License Server

Including the license server information with the `docker build` command means you do not have to pass it when running the container.

```bash
# Build container with the license server.
docker build --build-arg LICENSE_SERVER=27000@MyServerName -t matlab/databricks/desktop:R2026b-dbx17.3 .

# Run the container without needing to pass license information.
```

If you did not provide the license server information when building the image, then provide it when running the container. Set the environment variable `MLM_LICENSE_FILE` using the `-e` flag, with the  network license manager's location in the format `port@hostname`.

```bash
# Start MATLAB, print version information, and exit (local testing).
docker run --init --rm -e MLM_LICENSE_FILE=27000@MyServerName --entrypoint=matlab matlab/databricks/desktop:R2026b-dbx17.3 -batch ver
```

On Databricks, you can set the `MLM_LICENSE_FILE` environment variable when creating the compute cluster. For instructions on setting environment variables in Databricks, see [Databricks Cluster Configuration](https://docs.databricks.com/aws/en/compute/configure#environment-variables).

#### Build an Image Using a Custom PyPI Index

If your network restricts access to the public PyPI registry, you can specify a custom PyPI index URL (for example, an internal Artifactory instance). This value is only used during the build and is not stored in the final image.

```bash
docker build --build-arg PIP_INDEX_URL=https://my-artifactory.example.com/api/pypi/pypi-remote/simple -t matlab/databricks/desktop:R2026b-dbx17.3 .
```

#### Build an Image with Additional Python Packages

To install additional Python packages into the image at build time, use the `ADDITIONAL_PIP_PACKAGES` argument. Provide a space-separated list of packages, with optional version specifiers.

```bash
docker build --build-arg ADDITIONAL_PIP_PACKAGES="numpy==2.1.3 pandas>=2.0" -t matlab/databricks/desktop:R2026b-dbx17.3 .
```

The build fails if any specified package cannot be installed, ensuring the resulting image always contains the packages you requested.

#### Build an Image Without the Context Tag

By default, the image identifies itself to MathWorks as MATLAB on Databricks using the context tag `MATLAB:DATABRICKS:V1`. The tag is sent in two places:

- When the image is built, MATLAB Package Manager (`mpm`) includes the tag with the installation information it reports.
- When the container runs, the tag is set in the `MW_CONTEXT_TAGS` environment variable, and MATLAB and MATLAB Proxy include it with the usage information they report.

To build the image without the context tag, set the `MW_CONTEXT_TAGS` argument to an empty value. MathWorks then cannot tell that the installation and usage come from MATLAB on Databricks.

```bash
docker build --build-arg MW_CONTEXT_TAGS= -t matlab/databricks/desktop:R2026b-dbx17.3 .
```

#### Use the Databricks JDBC Driver

The image includes the Databricks OSS JDBC driver, which you can use with Database Toolbox to query data in Databricks. For details, see [Query Data in Databricks from MATLAB Using Database Toolbox](../../../guides/query-data-using-database-toolbox.md). The driver JAR file and its license are downloaded to the `/drivers/jdbc` folder in the image.

The image sets the environment variable `MW_DATABRICKS_JDBC_DRIVER_DIR` to `/drivers/jdbc`. The MATLAB Interface for Databricks package uses this variable to find the JDBC driver. To use a driver stored in a different folder, set `MW_DATABRICKS_JDBC_DRIVER_DIR` to the folder that contains the driver JAR file. You can set the variable in the `spark_env_vars` section of your cluster configuration or cluster policy:

```json
"spark_env_vars.MW_DATABRICKS_JDBC_DRIVER_DIR": {
    "type": "fixed",
    "value": "/Volumes/mycatalog/myschema/myvolume/jdbc"
  }
```

#### Use MATLAB Libraries Outside MATLAB

MATLAB sets `LD_LIBRARY_PATH` for its own process when it starts, so you do not need to set anything to use MATLAB. The image does not add MATLAB library folders to `LD_LIBRARY_PATH` for processes outside MATLAB. This avoids conflicts between libraries that ship with MATLAB and system or Python libraries used by Databricks. If you want to run compiled MATLAB code outside MATLAB (for example, a Python package built with MATLAB Compiler SDK&trade;) against the MATLAB installation in the image, set `LD_LIBRARY_PATH` yourself.

The value below assumes the default MATLAB installation folder, `/opt/matlab/R2026b`. If your image uses a different MATLAB release or installation folder, replace `/opt/matlab/R2026b` with that folder.

```bash
/opt/matlab/R2026b/runtime/glnxa64:/opt/matlab/R2026b/bin/glnxa64:/opt/matlab/R2026b/sys/os/glnxa64:/opt/matlab/R2026b/extern/bin/glnxa64:/opt/matlab/R2026b/sys/opengl/lib/glnxa64
```

**For the whole cluster:** In Databricks, open your cluster and go to **Edit > Advanced > Spark > Environment variables**, then add:

```bash
LD_LIBRARY_PATH=/opt/matlab/R2026b/runtime/glnxa64:/opt/matlab/R2026b/bin/glnxa64:/opt/matlab/R2026b/sys/os/glnxa64:/opt/matlab/R2026b/extern/bin/glnxa64:/opt/matlab/R2026b/sys/opengl/lib/glnxa64
```

Restart the cluster for the change to take effect. Administrators can also set this for all users of a policy. See [Create a Cluster Policy for MATLAB Desktop on Databricks](../../../guides/admin/create-cluster-policy-for-matlab-on-databricks.md#use-matlab-libraries-outside-matlab).

**For a single notebook:** The Linux dynamic loader reads `LD_LIBRARY_PATH` only when a process starts, so setting it with `os.environ` in a running Python notebook does not take effect for that notebook's Python process. Instead, set it for a new process that you start from the notebook, for example in a `%sh` cell:

```bash
%sh
export LD_LIBRARY_PATH=/opt/matlab/R2026b/runtime/glnxa64:/opt/matlab/R2026b/bin/glnxa64:/opt/matlab/R2026b/sys/os/glnxa64:/opt/matlab/R2026b/extern/bin/glnxa64:/opt/matlab/R2026b/sys/opengl/lib/glnxa64
python my_script.py
```

## More MATLAB Docker Resources

- To view Dockerfiles for various MATLAB releases and platforms, see [MATLAB Container Images (GitHub)]. To view the Dockerfile for R2026b, see [MATLAB R2026b Container Image (GitHub)](https://github.com/mathworks-ref-arch/container-images/blob/main/matlab-deps/r2026b/ubuntu22.04/Dockerfile).

----

Copyright 2026 The MathWorks, Inc.
