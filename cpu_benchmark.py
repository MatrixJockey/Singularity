"""
CPU Benchmark Suite

This script provides comprehensive CPU benchmarking including:
1. Single-core vs Multi-core performance
2. Integer arithmetic operations (MIPS)
3. Floating-point operations (MFLOPS)
4. Memory operations
5. Matrix operations
6. Overall CPU performance score

Usage:
    python cpu_benchmark.py
"""

import multiprocessing
import time
import math
import platform
import sys
from multiprocessing import Pool


# ============================================================================
# Benchmark Functions
# ============================================================================

def integer_arithmetic_benchmark(iterations=10000000):
    """
    Benchmark integer arithmetic operations.
    Returns: Operations per second (MIPS - Million Instructions Per Second)
    """
    start_time = time.time()
    
    result = 0
    for i in range(iterations):
        result += i * 2
        result -= i
        result *= 2
        result //= 2
    
    elapsed = time.time() - start_time
    operations = iterations * 4  # 4 operations per iteration
    mips = (operations / elapsed) / 1_000_000
    
    return mips, elapsed


def floating_point_benchmark(iterations=10000000):
    """
    Benchmark floating-point arithmetic operations.
    Returns: MFLOPS (Million Floating Point Operations Per Second)
    """
    start_time = time.time()
    
    result = 0.0
    for i in range(iterations):
        result += math.sqrt(i * 1.5)
        result *= 1.001
        result = math.sin(result)
        result = math.cos(result)
    
    elapsed = time.time() - start_time
    operations = iterations * 4  # 4 floating-point operations per iteration
    mflops = (operations / elapsed) / 1_000_000
    
    return mflops, elapsed


def memory_benchmark(size_mb=100):
    """
    Benchmark memory operations (read/write).
    Returns: Memory bandwidth in MB/s
    """
    size = size_mb * 1024 * 1024  # Convert MB to bytes
    iterations = size // 8  # Assuming 8 bytes per element (float64)
    
    # Memory write benchmark
    start_time = time.time()
    data = [0.0] * iterations
    for i in range(iterations):
        data[i] = i * 1.5
    write_time = time.time() - start_time
    
    # Memory read benchmark
    start_time = time.time()
    total = 0.0
    for i in range(iterations):
        total += data[i]
    read_time = time.time() - start_time
    
    total_time = write_time + read_time
    bandwidth_mb_per_sec = (size * 2) / total_time / (1024 * 1024)  # 2x for read+write
    
    return bandwidth_mb_per_sec, total_time


def matrix_operations_benchmark(size=1000):
    """
    Benchmark matrix operations (multiplication, addition).
    Returns: Matrix operations per second
    """
    try:
        import numpy as np
        use_numpy = True
    except ImportError:
        use_numpy = False
    
    if use_numpy:
        # NumPy version (much faster)
        start_time = time.time()
        a = np.random.rand(size, size)
        b = np.random.rand(size, size)
        c = np.dot(a, b)  # Matrix multiplication
        d = a + b  # Matrix addition
        elapsed = time.time() - start_time
        
        operations_per_sec = 2.0 / elapsed  # 2 operations (multiply + add)
        return operations_per_sec, elapsed, "NumPy"
    else:
        # Pure Python version (slower but works without NumPy)
        start_time = time.time()
        # Create matrices
        a = [[0.0] * size for _ in range(size)]
        b = [[0.0] * size for _ in range(size)]
        
        # Initialize with random values
        for i in range(size):
            for j in range(size):
                a[i][j] = (i + j) * 0.001
                b[i][j] = (i - j) * 0.001
        
        # Matrix addition
        c = [[a[i][j] + b[i][j] for j in range(size)] for i in range(size)]
        
        elapsed = time.time() - start_time
        operations_per_sec = 1.0 / elapsed  # 1 operation (addition only, multiplication is too slow)
        return operations_per_sec, elapsed, "Pure Python"


def cpu_intensive_task(n):
    """CPU-intensive task for multi-core benchmarking."""
    total = 0
    for i in range(n):
        total += i * i * math.sqrt(i)
    return total


def single_core_benchmark():
    """Benchmark single-core CPU performance."""
    print("Running single-core benchmark...")
    iterations = 10000000  # Increased for more accurate measurement
    
    start_time = time.time()
    result = cpu_intensive_task(iterations)
    elapsed = time.time() - start_time
    
    return elapsed, result


def multi_core_benchmark(num_cores=None):
    """Benchmark multi-core CPU performance."""
    if num_cores is None:
        num_cores = multiprocessing.cpu_count()
    
    print(f"Running multi-core benchmark ({num_cores} cores)...")
    # Total work should be same as single-core, divided across cores
    total_iterations = 10000000
    iterations_per_core = total_iterations // num_cores
    tasks = [iterations_per_core] * num_cores
    
    start_time = time.time()
    with Pool(processes=num_cores) as pool:
        results = pool.map(cpu_intensive_task, tasks)
    elapsed = time.time() - start_time
    
    return elapsed, results


def calculate_cpu_score(mips, mflops, bandwidth, matrix_ops, speedup):
    """
    Calculate overall CPU performance score.
    Normalizes different metrics and combines them into a single score.
    """
    # Normalize scores (arbitrary weights, can be adjusted)
    score = (
        (mips / 1000) * 0.2 +           # 20% weight for integer ops
        (mflops / 100) * 0.3 +            # 30% weight for floating-point ops
        (bandwidth / 1000) * 0.2 +        # 20% weight for memory bandwidth
        (matrix_ops * 10) * 0.2 +         # 20% weight for matrix ops
        (speedup) * 0.1                   # 10% weight for multi-core efficiency
    )
    
    return score


# ============================================================================
# Main Benchmark Runner
# ============================================================================

def run_cpu_benchmark():
    """Run comprehensive CPU benchmark suite."""
    
    print("="*70)
    print("CPU Benchmark Suite")
    print("="*70)
    print(f"Platform: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version.split()[0]}")
    print(f"CPU Cores: {multiprocessing.cpu_count()}")
    print(f"CPU Architecture: {platform.machine()}")
    print("="*70)
    
    results = {}
    
    # 1. Integer Arithmetic Benchmark
    print("\n[1/6] Integer Arithmetic Benchmark (MIPS)...")
    mips, elapsed = integer_arithmetic_benchmark()
    results['mips'] = mips
    print(f"  Result: {mips:.2f} MIPS")
    print(f"  Time: {elapsed:.2f} seconds")
    
    # 2. Floating-Point Benchmark
    print("\n[2/6] Floating-Point Arithmetic Benchmark (MFLOPS)...")
    mflops, elapsed = floating_point_benchmark()
    results['mflops'] = mflops
    print(f"  Result: {mflops:.2f} MFLOPS")
    print(f"  Time: {elapsed:.2f} seconds")
    
    # 3. Memory Benchmark
    print("\n[3/6] Memory Operations Benchmark...")
    bandwidth, elapsed = memory_benchmark(size_mb=50)  # Reduced size for faster benchmark
    results['bandwidth'] = bandwidth
    print(f"  Result: {bandwidth:.2f} MB/s")
    print(f"  Time: {elapsed:.2f} seconds")
    
    # 4. Matrix Operations Benchmark
    print("\n[4/6] Matrix Operations Benchmark...")
    matrix_ops, elapsed, implementation = matrix_operations_benchmark(size=500)  # Reduced size
    results['matrix_ops'] = matrix_ops
    print(f"  Result: {matrix_ops:.4f} operations/sec ({implementation})")
    print(f"  Time: {elapsed:.2f} seconds")
    
    # 5. Single-Core vs Multi-Core Performance
    print("\n[5/6] Single-Core Performance...")
    single_time, _ = single_core_benchmark()
    results['single_core_time'] = single_time
    print(f"  Time: {single_time:.2f} seconds")
    
    print("\n[6/6] Multi-Core Performance...")
    multi_time, _ = multi_core_benchmark()
    results['multi_core_time'] = multi_time
    print(f"  Time: {multi_time:.2f} seconds")
    
    speedup = single_time / multi_time
    results['speedup'] = speedup
    print(f"  Multi-core speedup: {speedup:.2f}x")
    
    # Calculate overall CPU score
    cpu_score = calculate_cpu_score(
        results['mips'],
        results['mflops'],
        results['bandwidth'],
        results['matrix_ops'],
        results['speedup']
    )
    results['cpu_score'] = cpu_score
    
    # Print summary
    print("\n" + "="*70)
    print("BENCHMARK SUMMARY")
    print("="*70)
    print(f"Integer Operations:      {results['mips']:.2f} MIPS")
    print(f"Floating-Point Ops:      {results['mflops']:.2f} MFLOPS")
    print(f"Memory Bandwidth:        {results['bandwidth']:.2f} MB/s")
    print(f"Matrix Operations:       {results['matrix_ops']:.4f} ops/sec")
    print(f"Single-Core Time:        {results['single_core_time']:.2f} seconds")
    print(f"Multi-Core Time:         {results['multi_core_time']:.2f} seconds")
    print(f"Multi-Core Speedup:      {results['speedup']:.2f}x")
    print(f"\nOverall CPU Score:       {cpu_score:.2f}")
    print("="*70)
    
    return results


if __name__ == "__main__":
    """
    Run CPU benchmark when executed directly.
    """
    try:
        results = run_cpu_benchmark()
        print("\nBenchmark completed successfully!")
    except KeyboardInterrupt:
        print("\n\nBenchmark interrupted by user")
    except Exception as e:
        print(f"\n\nError during benchmark: {e}")
        import traceback
        traceback.print_exc()

