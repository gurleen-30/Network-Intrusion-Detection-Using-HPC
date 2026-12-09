"""HPC performance metrics: runtime, speedup, and efficiency."""


def calculate_speedup(sequential_time, parallel_time):
    if parallel_time <= 0:
        raise ValueError("parallel_time must be greater than zero")
    return sequential_time / parallel_time


def calculate_efficiency(speedup, process_count):
    if process_count <= 0:
        raise ValueError("process_count must be greater than zero")
    return speedup / process_count
