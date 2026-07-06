                               # uestion on Multi-Threading


# 1. Write a Python program that creates a worker thread which prints “Hello
# from worker thread” while the main thread prints “Hello from main thread”, and
# ensure that the main thread waits for the worker thread to finish execution
# before the program exits.
print("1.working and main thread")

import threading
def worker():
    print("Hello from worker thread")
t = threading.Thread(target=worker)
t.start()
print("Hello from main thread")
t.join()
print("Program Finished")
# Hello from worker thread
# Hello from main thread
# Program Finished

# 2.Write a Python program that creates three separate threads where each
# thread prints numbers from 1 to 5, and every printed number must be prefixed
# with the name of the thread that printed it, such as “Thread-1: 3”.
print("2. Three Threads Printing Numbers")

import threading
def print_numbers():
    for i in range(1, 6):
        print(f"{threading.current_thread().name}: {i}")
threads = []
for i in range(3):
    t = threading.Thread(target=print_numbers, name=f"Thread-{i+1}")
    threads.append(t)
    t.start()
for t in threads:
    t.join()

# Thread-1: 1
# Thread-1: 2
# Thread-1: 3
# Thread-1: 4
# Thread-1: 5
# Thread-2: 1
# Thread-2: 2
# Thread-2: 3
# Thread-2: 4
# Thread-2: 5
# Thread-3: 1
# Thread-3: 2
# Thread-3: 3
# Thread-3: 4
# Thread-3: 5

# 3.Write a Python program in which a thread accepts two integer arguments,
# computes their sum, prints the result from inside the thread, and ensures that
# the main thread waits until the worker thread completes execution.
print("3. Sum of Two Numbers Using Thread")

import threading
def add(a, b):
    print("Sum =", a + b)
t = threading.Thread(target=add, args=(10, 20))
t.start()
t.join()
print("Main thread completed")

# Sum = 30
# Main thread completed

# 4.Write a Python program where two threads increment a shared variable named
# counter exactly 100000 times each without using any synchronization mechanism,
# and print the final value of the counter to demonstrate inconsistent or
# incorrect results caused by a race condition.
print("4. Race Condition (Without Lock)")

import threading
counter = 0
def increment():
    global counter
    for _ in range(100000):
        counter += 1
t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()
t1.join()
t2.join()
print("Counter =", counter)

# Counter = 186745
# or
# Counter = 194528

# 5.Modify the previous program so that the shared variable counter is updated
# in a thread-safe manner using threading.Lock, and ensure that the final printed
# value of the counter is always correct.
print("5. Race Condition Fixed Using Lock")

import threading
counter = 0
lock = threading.Lock()
def increment():
    global counter
    for _ in range(100000):
        with lock:
            counter += 1
t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()
t1.join()
t2.join()
print("Counter =", counter)

# Counter = 200000

# 6.Write a Python program where one thread prints “A started” and then sleeps
# for two seconds, another thread prints “B started”, and the execution order is
# controlled in such a way that the second thread starts only after the first
# thread has completely finished.
print("6. Sequential Thread Execution")

import threading
import time
def thread_a():
    print("A started")
    time.sleep(2)
    print("A finished")
def thread_b():
    print("B started")
    print("B finished")
t1 = threading.Thread(target=thread_a)
t2 = threading.Thread(target=thread_b)
t1.start()
t1.join()
t2.start()
t2.join()

# A started
# A finished
# B started
# B finished

# 7.Write a Python program in which three worker threads wait until a
# synchronization signal is received, the main thread sleeps for two seconds and
# then signals all waiting threads using an event, after which each worker thread
# prints a message indicating that it has started execution.
print("7. Event Synchronization")

import threading
import time
event = threading.Event()
def worker(num):
    print(f"Worker {num} waiting...")
    event.wait()
    print(f"Worker {num} started")
threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(i+1,))
    threads.append(t)
    t.start()
time.sleep(2)
print("Main thread sending signal")
event.set()
for t in threads:
    t.join()

# Worker 1 waiting...
# Worker 2 waiting...
# Worker 3 waiting...

# Main thread sending signal
# Worker 1 started
# Worker 2 started
# Worker 3 started
# or
# Worker 2 started
# Worker 3 started
# Worker 1 started
# Explanation: After the event is set, all waiting threads continue,
# but their order is not guaranteed.

# 8. Write a Python program that creates five threads competing for a shared
# resource, restricts access so that only two threads can enter the critical
# section at the same time using a semaphore, and prints a message whenever a
# thread enters and exits the critical section.
print("8. Semaphore Example")

import threading
import time
semaphore = threading.Semaphore(2)
def worker(num):
    print(f"Thread {num} waiting")
    with semaphore:
        print(f"Thread {num} entered critical section")
        time.sleep(2)
        print(f"Thread {num} exited critical section")
threads = []
for i in range(5):
    t = threading.Thread(target=worker, args=(i+1,))
    threads.append(t)
    t.start()
for t in threads:
    t.join()
#
# Thread 1 waiting
# Thread 1 entered critical section
#
# Thread 2 waiting
# Thread 2 entered critical section
#
# Thread 3 waiting
# Thread 4 waiting
# Thread 5 waiting
#
# Thread 1 exited critical section
# Thread 3 entered critical section
#
# Thread 2 exited critical section
# Thread 4 entered critical section
#
# Thread 3 exited critical section
# Thread 5 entered critical section
#
# Thread 4 exited critical section
# Thread 5 exited critical section
# Explanation: Only 2 threads can enter the critical section simultaneously.

# 9.Write a Python program that starts a daemon thread running an infinite
# loop which repeatedly prints “Running in background”, while the main thread
# sleeps for two seconds and then exits, and observe what happens to the daemon
# thread when the main program terminates.
print("9. Daemon Thread")

import threading
import time
def background():
    while True:
        print("Running in background")
        time.sleep(0.5)
t = threading.Thread(target=background, daemon=True)
t.start()
time.sleep(2)
print("Main thread exiting")

# Running in background
# Running in background
# Running in background
# Running in background
# Main thread exiting
# Explanation: After the main thread exits, the daemon thread is automatically terminated.

# 10. Write a Python program using ThreadPoolExecutor with three worker threads
# that submits tasks to compute the square of numbers from 1 to 5 and prints each
# result as soon as the corresponding task completes.
print("10. ThreadPoolExecutor")

from concurrent.futures import ThreadPoolExecutor, as_completed
def square(n):
    return n * n
with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(square, i) for i in range(1, 6)]
    for future in as_completed(futures):
        print(future.result())
#
# 1
# 4
# 9
# 16
# 25
# or
# 4
# 1
# 16
# 9
# 25