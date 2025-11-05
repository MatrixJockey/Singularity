# Python Multiprocessing Tutorial

This tutorial covers the fundamentals of multiprocessing in Python, which allows you to run multiple processes in parallel to utilize multiple CPU cores.

## Key Concepts

### 1. Process vs Thread
- **Process**: Separate memory space, more isolated, can use multiple CPU cores
- **Thread**: Shared memory space, less overhead, but limited by Global Interpreter Lock (GIL) in Python
- **Multiprocessing**: Best for CPU-bound tasks (calculations, data processing)
- **Threading**: Best for I/O-bound tasks (file operations, network requests)

### 2. Basic Components

#### Process
- Creates a new process that runs a function
- `Process(target=function, args=(arg1, arg2))`
- `.start()` - begins execution
- `.join()` - waits for completion

#### Pool
- Manages a pool of worker processes
- Efficient for applying the same function to many inputs
- `Pool.map(function, iterable)` - parallel execution
- Automatically manages process lifecycle

#### Queue
- Thread-safe and process-safe data structure
- Allows communication between processes
- `.put(item)` - add item
- `.get()` - retrieve item

#### Shared Memory
- **Value**: Single shared value (int, float, etc.)
- **Array**: Shared array of values
- Requires **Lock** for synchronization to prevent race conditions

#### Manager
- Provides shared objects (lists, dicts, etc.)
- More flexible but slower than Value/Array
- Useful for complex shared data structures

## Examples Explained

### Example 1: Basic Process
Shows how to create and run multiple processes. Each process runs independently and can execute in parallel.

### Example 2: Process Pool
Demonstrates efficient parallel processing using a pool of workers. Perfect for applying the same function to a list of inputs.

### Example 3: Queue
Shows how processes can communicate by passing data through a queue. Producer-consumer pattern.

### Example 4: Shared Memory
Illustrates sharing data between processes using Value and Array. Important: use locks to prevent race conditions!

### Example 5: Performance Comparison
Compares sequential vs parallel execution. Shows the speedup you can achieve with multiprocessing.

### Example 6: Manager
Uses Manager for sharing complex objects like lists and dictionaries between processes.

## Important Notes

1. **Always use `if __name__ == "__main__"`**: This is crucial on Windows and good practice on all platforms. It prevents infinite process creation.

2. **GIL (Global Interpreter Lock)**: Python's GIL prevents threads from truly running in parallel for CPU-bound tasks. Multiprocessing bypasses this by using separate processes.

3. **Synchronization**: When multiple processes modify shared data, use locks to prevent race conditions.

4. **Overhead**: Creating processes has overhead. Multiprocessing is most beneficial for CPU-intensive tasks that take significant time.

5. **Pickling**: Functions and arguments must be picklable (serializable) to work with multiprocessing.

## Running the Tutorial

```bash
python multiprocessing_tutorial.py
```

## When to Use Multiprocessing

✅ **Good for:**
- CPU-intensive calculations
- Data processing tasks
- Image/video processing
- Machine learning model training
- Scientific computations

❌ **Not ideal for:**
- Simple, fast tasks (overhead exceeds benefit)
- I/O-bound tasks (use threading or asyncio instead)
- Tasks requiring frequent communication (overhead is high)

## Best Practices

1. Use `Pool` for simple parallel tasks
2. Use `Process` for more complex workflows
3. Always use locks when modifying shared data
4. Consider the overhead: ensure tasks are substantial enough
5. Limit the number of processes to CPU count (avoid over-subscription)

