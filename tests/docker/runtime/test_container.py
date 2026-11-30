# Copyright 2026 The MathWorks, Inc.

import pytest


@pytest.mark.parametrize("docker_host", [{"command": "sleep infinity"}], indirect=True)
class TestContainer:
    @pytest.mark.parametrize(
        "package",
        [
            "wget",
            "curl",
            "unzip",
            "ca-certificates",
        ],
    )
    def test_system_packages(self, docker_host, package):
        """
        Verifies that essential system packages are installed.
        """
        assert docker_host.package(package).is_installed

    @pytest.mark.parametrize(
        "user",
        [
            "root",
            "ubuntu",
        ],
    )
    def test_users(self, docker_host, user):
        """
        Verifies that expected users exist in the container.
        """
        assert docker_host.user(user).exists

    def test_mcrroot(self, docker_host, matlab_release):
        """
        Verifies that MCRROOT points to the MATLAB Runtime install location.
        """
        expected_value = f"/MATLAB_Runtime/{matlab_release}"
        actual_value = docker_host.environment().get("MCRROOT", "")
        assert actual_value == expected_value, (
            f"Expected MCRROOT={expected_value}, but got {actual_value}"
        )

    def test_ld_lib_path(self, docker_host, matlab_release):
        """
        Verifies that LD_LIBRARY_PATH is correctly set for MATLAB Runtime.
        """
        mcr_install_location = f"/MATLAB_Runtime/{matlab_release}"
        expected_value = f"{mcr_install_location}/runtime/glnxa64:{mcr_install_location}/bin/glnxa64:{mcr_install_location}/sys/os/glnxa64:{mcr_install_location}/extern/bin/glnxa64:{mcr_install_location}/sys/opengl/lib/glnxa64"
        actual_value = docker_host.environment().get("LD_LIBRARY_PATH", "")
        assert actual_value == expected_value, (
            f"Expected LD_LIBRARY_PATH={expected_value}, but got {actual_value}"
        )

    def test_mw_runtime_release(self, docker_host, matlab_release):
        """
        Verifies the MW_RUNTIME_RELEASE environment variable.
        """
        actual_value = docker_host.environment().get("MW_RUNTIME_RELEASE", "")
        assert actual_value == matlab_release, (
            f"Expected MW_RUNTIME_RELEASE={matlab_release}, but got {actual_value}"
        )

    def test_databricks_runtime(self, docker_host, databricks_runtime):
        """
        Verifies the Databricks Runtime version environment variable.
        """
        actual_value = docker_host.environment().get("DATABRICKS_RUNTIME_VERSION", "")
        assert actual_value == databricks_runtime, (
            f"Expected DATABRICKS_RUNTIME_VERSION={databricks_runtime}, but got {actual_value}"
        )

    def test_working_directory(self, docker_host):
        """
        Verifies that the working directory is set to /root.
        """
        assert docker_host.check_output("pwd") == "/root"
