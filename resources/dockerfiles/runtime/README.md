# Create MATLAB Runtime Container Image for Databricks

Use this guide to build and customize a Docker&reg; container for using MATLAB&reg; Runtime in Databricks.

You require MATLAB Runtime to run libraries compiled with MATLAB&reg; Compiler&trade;,
MATLAB&reg; Compiler SDK&trade; or Simulink&reg; Compiler&trade;.

By default, the [Dockerfile](./Dockerfile) in this folder:

1. Builds on Databricks Runtime 18 LTS (the [databricksruntime/standard:18.3-LTS](https://hub.docker.com/r/databricksruntime/standard/tags) image).
2. Installs the latest update of MATLAB Runtime for R2026b using [MATLAB Package Manager](https://github.com/mathworks-ref-arch/matlab-dockerfile/blob/main/MPM.md).
3. Installs required 3rd party dependencies for MATLAB Runtime.

## Requirements

- Docker

## Build Instructions

### Get Sources

[Download the latest release (`matlab-on-databricks.zip`)](https://github.com/mathworks-ref-arch/matlab-on-databricks/releases/latest/download/matlab-on-databricks.zip) from GitHub&reg;,
then unzip it and navigate to the appropriate folder.

```bash
unzip matlab-on-databricks.zip
cd matlab-on-databricks/resources/dockerfiles/runtime
```

Alternatively, clone this repository and navigate to the appropriate folder.

```bash
git clone https://github.com/mathworks-ref-arch/matlab-on-databricks.git
cd matlab-on-databricks/resources/dockerfiles/runtime
```

### Build Docker Image

Build container with a name and tag of your choice.

```bash
docker build -t matlab/databricks/runtime:r2026b-dbx18.3 --build-arg MATLAB_UPDATE=U2 .
```

To customize your Docker image, you can specify  arguments with the `docker build` command or by directly modifying the [Dockerfile](../runtime/Dockerfile).

| Argument Name | Default value | Description |
| --- | --- | --- |
| DATABRICKS_RUNTIME_VERSION | 18.3 | A valid LTS [Databricks Runtime Version](https://docs.databricks.com/aws/en/release-notes/runtime/). Use the version in the Docker image tag, for example `18.3` for Databricks Runtime 18 LTS. Also see [Databricks Runtime tags on Dockerhub](https://hub.docker.com/r/databricksruntime/standard/tags). |
| MATLAB_RELEASE | R2026b | MATLAB release to install, for example, `R2024b`. |
| MATLAB_UPDATE | *unset* | The update to install for a given MATLAB release (for example, `U1` for update 1 of the specified `MATLAB_RELEASE`, or `U0` for the initial release). To install the latest available update, leave this argument unset. For details, see [MATLAB Release Name (MathWorks)](https://www.mathworks.com/help/install/ug/mpminstall.html#mw_37e5e202-ecc6-4e61-9fa4-22b81f9931d3). |
| INCLUDE_GPU | 0 | Whether to install the GPU libraries for MATLAB Runtime. Set to `1` to include them. |
| MW_CONTEXT_TAGS | MATLAB_RUNTIME:DATABRICKS:V1 | Context tag that identifies the image as MATLAB Runtime on Databricks. MATLAB Package Manager (`mpm`) includes the tag with the installation information it reports. The tag is used only at build time. To build the image without the tag, set this argument to an empty value. |

Example:

```bash
# Build docker image for MATLAB R2024b and Databricks 15.4
docker build \
    -t "matlab/databricks/runtime:r2024b-dbx15.4" \
    --build-arg MATLAB_RELEASE=R2024b \
    --build-arg DATABRICKS_RUNTIME_VERSION="15.4" \
    --build-arg MATLAB_DEPS_URL="https://raw.githubusercontent.com/mathworks-ref-arch/container-images/refs/heads/main/matlab-deps/r2024b/ubuntu22.04/base-dependencies.txt" \
    --build-arg MATLAB_UPDATE=U7 \
    --build-arg UBUNTU_VERSION="22.04" \
    -f Dockerfile .
```

> [!NOTE]
> Starting in R2026b, MATLAB Runtime does not include a Java® Runtime Environment (JRE). If your compiled code uses Java, for example for JDBC database connections, configure MATLAB Runtime to use a Java installation with `matlab_jenv`. For details, see [Configure MATLAB Runtime to Use Java (MathWorks)](https://www.mathworks.com/help/compiler/configure-matlab-runtime-to-use-java.html).

----
Copyright 2026 The MathWorks, Inc.
