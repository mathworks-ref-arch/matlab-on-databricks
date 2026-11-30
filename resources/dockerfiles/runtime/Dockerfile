# syntax=docker/dockerfile:1
# check=skip=all

# Copyright 2025-2026 The MathWorks, Inc.

# Dockerfile to add the MATLAB Runtime to the databricksruntime/<version> image

## Dockerfile to build MATLAB Container where:
# 1. Base image is Databricks Runtime
# 2. MATLAB Runtime dependencies are installed from mathworks-ref-arch/container-images repository
# 3. MATLAB Runtime is installed using MATLAB Package Manager

# Specify the Databricks Image Runtime Version to use as the base image. Example 16.4, 17.3, 18.3 (18.3 is Databricks Runtime 18 LTS)
ARG DATABRICKS_RUNTIME_VERSION=18.3
# Specify the version of Ubuntu used in the base image.
ARG UBUNTU_VERSION=24.04
# Specify the MATLAB release to install.
ARG MATLAB_RELEASE=R2026b
# Specify a MATLAB release update version (for example, U0 for the base release, or U1 for update 1).
# For details, see: https://www.mathworks.com/help/install/ug/mpminstall.html#mw_37e5e202-ecc6-4e61-9fa4-22b81f9931d3
# To install the latest available update, leave this argument empty.
ARG MATLAB_UPDATE=""
# Specify the MATLAB Runtime install location.
ARG MCR_INSTALL_LOCATION="/MATLAB_Runtime/${MATLAB_RELEASE}"
# Whether or not to include gpu libraries
ARG INCLUDE_GPU=0
# Context tags identifying this reference architecture, passed to mpm as --caller.
# MathWorks CI builds use MATLAB_RUNTIME:DATABRICKS:MW_GHA:V1, set in .github/workflows/docker-pipeline.yml.
ARG MW_CONTEXT_TAGS=MATLAB_RUNTIME:DATABRICKS:V1

#################################################################################################
## Build stage that installs MATLAB Runtime and its dependencies.
#################################################################################################

FROM databricksruntime/standard:${DATABRICKS_RUNTIME_VERSION}-LTS AS base-image
ARG UBUNTU_VERSION
ARG MATLAB_RELEASE
ARG MATLAB_UPDATE
ARG MCR_INSTALL_LOCATION
ARG INCLUDE_GPU
ARG DATABRICKS_RUNTIME_VERSION

USER root

# Updates the default shell to bash with pipefail
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# MATLAB Runtime dependencies to use
ARG MATLAB_DEPS_URL="https://raw.githubusercontent.com/mathworks-ref-arch/container-images/main/matlab-runtime-deps/${MATLAB_RELEASE}/ubuntu${UBUNTU_VERSION}/base-dependencies.txt"
ARG MATLAB_DEPENDENCIES="matlab-deps-${MATLAB_RELEASE}-base-dependencies.txt"
ARG ADDITIONAL_PACKAGES="wget curl unzip ca-certificates"

## Install dependencies
RUN export DEBIAN_FRONTEND=noninteractive && apt-get update \
    && apt-get install --no-install-recommends -y ${ADDITIONAL_PACKAGES} \
    && wget -q "$(echo "${MATLAB_DEPS_URL}" | tr "[:upper:]" "[:lower:]")" -O ${MATLAB_DEPENDENCIES} \
    && xargs -a ${MATLAB_DEPENDENCIES} -r apt-get install --no-install-recommends -y \
    && apt-get clean \
    && apt-get -y autoremove \
    && rm -rf /var/lib/apt/lists/* ${MATLAB_DEPENDENCIES}

WORKDIR /mcr-install
ARG MW_CONTEXT_TAGS

## Install MATLAB Runtime using MATLAB Package Manager
# Note: MATLAB_Runtime must be the only product in the mpm --products list.
RUN wget -q https://www.mathworks.com/mpm/glnxa64/mpm \
    && chmod +x mpm \
    && ./mpm install \
    ${MW_CONTEXT_TAGS:+--caller="${MW_CONTEXT_TAGS}"} \
    --release=${MATLAB_RELEASE}${MATLAB_UPDATE} \
    --destination=${MCR_INSTALL_LOCATION} \
    $(if [ "$INCLUDE_GPU" = "0" ]; then echo "--no-gpu"; fi) \
    --products MATLAB_Runtime \
    || (echo "MPM Installation Failure. See below for more information:" && cat /tmp/mathworks_root.log && false) \
    && rm -rf /tmp/mathworks_root.log \
    && rm -f ${MCR_INSTALL_LOCATION}/sys/os/glnxa64/libstdc++.so.6* \
    && cd / && rm -rf /mcr-install

# Work dir assumed by Databricks
WORKDIR /root

# This needs to be set for a Docker image based cluster. We need to know the server side version on Databricks Connect workflows.
# This environment variable exists in non-docker based workflows.
ENV DATABRICKS_RUNTIME_VERSION=${DATABRICKS_RUNTIME_VERSION}

# Enables checking the MATLAB Runtime version based on the cluster metadata rather than when the cluster is running.
ENV MW_RUNTIME_RELEASE=${MATLAB_RELEASE}

ENV MCRROOT=${MCR_INSTALL_LOCATION}

ENV LD_LIBRARY_PATH="${MCR_INSTALL_LOCATION}/runtime/glnxa64:${MCR_INSTALL_LOCATION}/bin/glnxa64:${MCR_INSTALL_LOCATION}/sys/os/glnxa64:${MCR_INSTALL_LOCATION}/extern/bin/glnxa64:${MCR_INSTALL_LOCATION}/sys/opengl/lib/glnxa64"
