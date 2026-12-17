# Run MATLAB on Databricks

[![Download Latest](https://img.shields.io/github/v/release/mathworks-ref-arch/matlab-on-databricks?label=Download%20Latest&logo=github&color=orange)](https://github.com/mathworks-ref-arch/matlab-on-databricks/releases/latest/download/matlab-on-databricks.zip) &nbsp; [![GitHub Downloads](https://img.shields.io/github/downloads/mathworks-ref-arch/matlab-on-databricks/total?label=Downloads&logo=github&color=blue)](https://github.com/mathworks-ref-arch/matlab-on-databricks/releases)

This repository shows how to run MATLAB&reg; workflows on Databricks&reg;.
<div align="center">
<img src="./resources/assets/MATLAB-in-Databricks.svg" alt="MATLAB on Databricks" width="800">
</div>

First, your organization's administrator needs to:

- [Set Up MATLAB on Databricks](./guides/admin/set-up-matlab-on-databricks.md)

Then, MATLAB users in your organization can:

- [Run MATLAB Interactively on Databricks](./guides/run-matlab-interactively-on-databricks.md)
  - Access the MATLAB desktop in your web browser, running on a Databricks cluster.

  - Develop and debug algorithms interactively before scaling out.

- [Query Data in Databricks from MATLAB](./guides/query-data-using-database-toolbox.md)
  - Run SQL queries on a Databricks cluster or SQL warehouse using  Database Toolbox&trade;.

- [Scale MATLAB Workflows on Databricks](./guides/scale-matlab-workflows-on-databricks.md)
  - Scale MATLAB code interactively on a single node using Parallel Computing Toolbox&trade;.

  - Perform Spark operations in MATLAB on a single node, for quick development and testing.

  - Combine Spark operations with compiled MATLAB or Simulink&reg; code for quick development in MATLAB, across multiple nodes.

  - Scale production workflows with compiled MATLAB or Simulink code for frequent and complex computations, across multiple nodes.

## Use MATLAB Libraries from Other Processes (Optional)

By default, the MATLAB image does not add MATLAB library folders to `LD_LIBRARY_PATH`. This avoids conflicts between libraries that ship with MATLAB and system or Python libraries used by Databricks. If you want to run compiled MATLAB code (for example, a Python package built with MATLAB Compiler SDK&trade;) against the MATLAB installation in the image, set `LD_LIBRARY_PATH` yourself.

The value below assumes the default MATLAB installation folder, `/opt/matlab/R2026b`. If your image uses a different MATLAB release or installation folder, replace `/opt/matlab/R2026b` with that folder.

```bash
/opt/matlab/R2026b/runtime/glnxa64:/opt/matlab/R2026b/bin/glnxa64:/opt/matlab/R2026b/sys/os/glnxa64:/opt/matlab/R2026b/extern/bin/glnxa64:/opt/matlab/R2026b/sys/opengl/lib/glnxa64
```

**For the whole cluster:** In Databricks, open your cluster and go to **Edit > Advanced > Spark > Environment variables**, then add:

```bash
LD_LIBRARY_PATH=/opt/matlab/R2026b/runtime/glnxa64:/opt/matlab/R2026b/bin/glnxa64:/opt/matlab/R2026b/sys/os/glnxa64:/opt/matlab/R2026b/extern/bin/glnxa64:/opt/matlab/R2026b/sys/opengl/lib/glnxa64
```

Restart the cluster for the change to take effect. Administrators can also set this for all users of a policy by adding a `spark_env_vars.LD_LIBRARY_PATH` field to the cluster policy.

**For a single notebook:** The Linux dynamic loader reads `LD_LIBRARY_PATH` only when a process starts, so setting it with `os.environ` in a running Python notebook does not take effect for that notebook's Python process. Instead, set it for a new process that you start from the notebook, for example in a `%sh` cell:

```bash
%sh
export LD_LIBRARY_PATH=/opt/matlab/R2026b/runtime/glnxa64:/opt/matlab/R2026b/bin/glnxa64:/opt/matlab/R2026b/sys/os/glnxa64:/opt/matlab/R2026b/extern/bin/glnxa64:/opt/matlab/R2026b/sys/opengl/lib/glnxa64
python my_script.py
```

## Contact Support

To request technical support or submit an enhancement request, [create a GitHub issue](https://github.com/mathworks-ref-arch/matlab-on-databricks/issues) or contact [databricks@mathworks.com](mailto:databricks@mathworks.com).

---------------

Copyright 2026 The MathWorks, Inc.
