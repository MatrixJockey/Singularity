"""
Multiprocessing Tutorial in Python

This script demonstrates key multiprocessing concepts:
1. Basic Process creation and execution
2. Process Pool for parallel tasks
3. Data sharing with Queue
4. Data sharing with shared memory (Value, Array)
5. Performance comparison between sequential and parallel execution
"""

import multiprocessing
import time
import os
from multiprocessing import Process, Pool, Queue, Value, Array, Manager


# ============================================================================
# Example 1: Basic Process Creation
# ============================================================================

def worker_function(name, duration):
    """A simple worker function that simulates work by sleeping."""
    print(f"Worker {name} (PID: {os.getpid()}) started")
    time.sleep(duration)
    print(f"Worker {name} (PID: {os.getpid()}) finished")


def example1_basic_process():
    """Demonstrates creating and starting multiple processes."""
    print("\n" + "="*60)
    print("Example 1: Basic Process Creation")
    print("="*60)
    
    # Create process objects
    p1 = Process(target=worker_function, args=("Alice", 2))
    p2 = Process(target=worker_function, args=("Bob", 2))
    
    # Start processes (they run in parallel)
    p1.start()
    p2.start()
    
    # Wait for processes to complete
    p1.join()
    p2.join()
    
    print("Both processes completed!")


# ============================================================================
# Example 2: Process Pool for Parallel Execution
# ============================================================================

def square_number(number):
    """Calculate square of a number (simulates CPU-intensive task)."""
    result = number * number
    process_id = os.getpid()
    print(f"Process {process_id}: {number}^2 = {result}")
    return result


def example2_process_pool():
    """Demonstrates using Process Pool for parallel execution."""
    print("\n" + "="*60)
    print("Example 2: Process Pool")
    print("="*60)
    
    # List of numbers to square
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # Create a pool with number of workers equal to CPU count
    num_workers = multiprocessing.cpu_count()
    print(f"Using {num_workers} worker processes")
    
    # Use Pool.map() to apply function to each element in parallel
    with Pool(processes=num_workers) as pool:
        results = pool.map(square_number, numbers)
    
    print(f"\nResults: {results}")


# ============================================================================
# Example 3: Data Sharing with Queue
# ============================================================================

def producer(queue, items):
    """Producer function that puts items into a queue."""
    for item in items:
        queue.put(item)
        print(f"Producer: Added {item} to queue")
        time.sleep(0.1)
    queue.put(None)  # Signal completion


def consumer(queue, name):
    """Consumer function that gets items from a queue."""
    while True:
        item = queue.get()
        if item is None:  # Termination signal
            break
        print(f"Consumer {name}: Processed {item}")
        time.sleep(0.2)


def example3_queue():
    """Demonstrates data sharing between processes using Queue."""
    print("\n" + "="*60)
    print("Example 3: Data Sharing with Queue")
    print("="*60)
    
    # Create a queue (thread-safe and process-safe)
    queue = Queue()
    
    # Create producer and consumer processes
    producer_process = Process(target=producer, args=(queue, [1, 2, 3, 4, 5]))
    consumer_process = Process(target=consumer, args=(queue, "Worker1"))
    
    # Start processes
    producer_process.start()
    consumer_process.start()
    
    # Wait for completion
    producer_process.join()
    consumer_process.join()
    
    print("Queue processing completed!")


# ============================================================================
# Example 4: Shared Memory with Value and Array
# ============================================================================

def increment_counter(shared_counter, lock):
    """Increment a shared counter (requires lock for thread-safety)."""
    for _ in range(1000):
        with lock:  # Acquire lock before modifying shared data
            shared_counter.value += 1


def modify_array(shared_array, index, lock):
    """Modify a specific index in shared array."""
    with lock:
        shared_array[index] = index * 10
        print(f"Process modified array[{index}] = {shared_array[index]}")


def example4_shared_memory():
    """Demonstrates shared memory using Value and Array."""
    print("\n" + "="*60)
    print("Example 4: Shared Memory (Value and Array)")
    print("="*60)
    
    # Create shared value (counter) and lock for synchronization
    shared_counter = Value('i', 0)  # 'i' = integer, initial value = 0
    lock = multiprocessing.Lock()
    
    # Create multiple processes that increment the counter
    processes = []
    num_processes = 4
    
    for i in range(num_processes):
        p = Process(target=increment_counter, args=(shared_counter, lock))
        processes.append(p)
        p.start()
    
    # Wait for all processes to complete
    for p in processes:
        p.join()
    
    print(f"Final counter value: {shared_counter.value} (expected: {num_processes * 1000})")
    
    # Example with shared array
    print("\n--- Shared Array Example ---")
    shared_array = Array('i', [0, 0, 0, 0, 0])  # 'i' = integer array
    
    processes = []
    for i in range(5):
        p = Process(target=modify_array, args=(shared_array, i, lock))
        processes.append(p)
        p.start()
    
    for p in processes:
        p.join()
    
    print(f"Final array: {list(shared_array)}")


# ============================================================================
# Example 5: Performance Comparison
# ============================================================================

def cpu_intensive_task(n):
    """CPU-intensive task: calculate sum of squares."""
    total = 0
    for i in range(n):
        total += i * i
    return total


def example5_performance_comparison():
    """Compares sequential vs parallel execution time."""
    print("\n" + "="*60)
    print("Example 5: Performance Comparison")
    print("="*60)
    
    # Data to process
    data = [1000000] * 8  # 8 tasks, each processing 1 million numbers
    
    # Sequential execution
    print("Running sequential execution...")
    start_time = time.time()
    sequential_results = [cpu_intensive_task(n) for n in data]
    sequential_time = time.time() - start_time
    print(f"Sequential time: {sequential_time:.2f} seconds")
    
    # Parallel execution
    print("\nRunning parallel execution...")
    start_time = time.time()
    with Pool(processes=multiprocessing.cpu_count()) as pool:
        parallel_results = pool.map(cpu_intensive_task, data)
    parallel_time = time.time() - start_time
    print(f"Parallel time: {parallel_time:.2f} seconds")
    
    # Compare results
    print(f"\nSpeedup: {sequential_time / parallel_time:.2f}x")
    print(f"Results match: {sequential_results == parallel_results}")


# ============================================================================
# Example 6: Manager for Complex Shared Objects
# ============================================================================

def add_to_list(shared_list, item):
    """Add item to shared list."""
    shared_list.append(item)
    print(f"Added {item} to shared list")


def example6_manager():
    """Demonstrates using Manager for complex shared objects."""
    print("\n" + "="*60)
    print("Example 6: Manager for Complex Shared Objects")
    print("="*60)
    
    # Manager allows sharing of complex objects (lists, dicts, etc.)
    with Manager() as manager:
        shared_list = manager.list()  # Shared list
        
        processes = []
        for i in range(5):
            p = Process(target=add_to_list, args=(shared_list, i))
            processes.append(p)
            p.start()
        
        for p in processes:
            p.join()
        
        print(f"Final shared list: {list(shared_list)}")


# ============================================================================
# Main execution
# ============================================================================

if __name__ == "__main__":
    """
    IMPORTANT: Always use if __name__ == "__main__" when using multiprocessing.
    This prevents infinite process creation on Windows and ensures proper
    initialization on all platforms.
    """
    
    print("Python Multiprocessing Tutorial")
    print(f"CPU Cores available: {multiprocessing.cpu_count()}")
    
    # Run examples
    try:
        example1_basic_process()
        time.sleep(1)
        
        example2_process_pool()
        time.sleep(1)
        
        example3_queue()
        time.sleep(1)
        
        example4_shared_memory()
        time.sleep(1)
        
        example5_performance_comparison()
        time.sleep(1)
        
        example6_manager()
        
        print("\n" + "="*60)
        print("All examples completed!")
        print("="*60)
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user")
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()

