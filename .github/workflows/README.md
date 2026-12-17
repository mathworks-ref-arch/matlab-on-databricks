# MATLAB on Databricks CI/CD Workflows

This directory contains the GitHub Actions workflows used to build, test, and release Docker images for **MATLAB on Databricks**.

The CI/CD setup is split into lightweight orchestration workflows and reusable workflows.

- **PR validation:** Runs code quality checks and only the required test/build jobs based on changed paths.
- **Release:** Builds matrix images, runs docker and integration tests, and pushes tested images to GHCR. System tests then run against the pushed images for the oldest and latest supported releases. Triggered by version tags, weekly schedule, or manual dispatch.
- **Manual validation:** Allows targeted developer-triggered build/test checks for a specific image config.

## Workflows

| Workflow File | Description |
| :--- | :--- |
| **`dev-pr.yml`** | Private-repo PR checks with path-based routing. Runs only relevant jobs and cancels stale runs on newer PR commits. |
| **`dev-manual.yml`** | Manual private-repo validation for build, build-and-test, or test scenarios. |
| **`run-precommit.yml`** | Reusable `pre-commit` workflow. |
| **`run-unit-tests.yml`** | Reusable shell and python unit tests for `mwhelpers`. |
| **`run-integration-tests.yml`** | Reusable integration tests workflow for `mwhelpers` against a Docker image pulled from GHCR. |
| **`docker-pipeline.yml`** | Reusable single-job workflow that builds a Docker image, runs docker and integration tests, and optionally pushes the tested image to GHCR. |
| **`run-system-tests.yml`** | Reusable system-test workflow that deploys a DAB bundle to Databricks against an already-pushed GHCR image and tears down resources. |
| **`release-public.yml`** | Release workflow triggered by version tags, weekly schedule, or manual dispatch. Runs full image matrix build, test, and push, then system tests for the oldest and latest releases. |
| **`release-assets.yml`** | Triggered when a release is published in the public repo. Attaches the repository as `matlab-on-databricks.zip`, which the **Download Latest** button in the [main README](/README.md) links to. GitHub counts downloads of this file. |

## Shared Actions

Steps used by more than one workflow live as composite actions in [`.github/actions`](../actions). Reference them with a local path after `actions/checkout`.

| Action | Description |
| :--- | :--- |
| **`free-disk-space`** | Removes unused preinstalled software from the runner so that there is enough disk space to build or pull the large MATLAB images. Use it in any job that builds or pulls these images: `uses: ./.github/actions/free-disk-space`. |

---------------

Copyright 2026 The MathWorks, Inc.

---------------
