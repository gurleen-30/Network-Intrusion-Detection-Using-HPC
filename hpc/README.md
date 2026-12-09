# HPC implementations

Keep the sequential reference implementation separate from parallel versions.

Suggested progression:
1. `sequential/`: baseline implementation.
2. `mpi/`: distribute independent data batches across MPI ranks.
3. `openmp/`: parallelize suitable CPU loops in C/C++.
4. `hybrid/`: combine MPI between processes/nodes and OpenMP threads within a node.

Benchmark identical workloads and verify that combined results match the baseline.
