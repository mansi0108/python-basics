# threading 

from threading import Thread 
from threading import Lock 
import time  

# def print_cube(num):
#     """function to print cube of given num"""
#     print("Cube: {}".format(num * num * num))

# def print_square(num):
#     """function to print square of given num"""
#     print("Square: {}".format(num * num))
#     # time.sleep(1)



# if __name__ == "__main__":
#   threading_count = 10;
#   threads = []
#   for i in range(threading_count):
#       t = Thread(target=print_square, args=(i,))
#       threads.append(t)

# for t in threads:
#       t.start()

# for t in threads:
#       t.join




# if __name__ == "__main__":
#     # creating thread
#     t1 = Thread(target=print_square, args=(10,))
#     t2 = Thread(target=print_cube, args=(10,))

#     # starting thread 1
#     t1.start()
#     # starting thread 2
#     t2.start()

#     # wait until thread 1 is completely executed
#     t1.join()
#     # wait until thread 2 is completely executed
#     t2.join()

#     print("Done!")


    # lock using context manager

# why ending value is one without lock?
#  because both threads are trying to read and write to the global variable db_value at the same time. This leads to a race condition where the final value of db_value is unpredictable and can be less than the expected value of 2.

db_value = 0

def increase(lock):
    global db_value
    with lock:
        local_copy = db_value
        local_copy += 1
        time.sleep(0.1)
        db_value = local_copy  # here we are updating the global variable db_value with the incremented value of local_copy
# how lock works?
# when db_value is being updated by one thread, the other thread will wait until the lock is released. This ensures that only one thread can access and modify db_value at a time, preventing race conditions and ensuring data integrity.

if __name__ == "__main__":

    lock = Lock()
    print("Start value:", db_value)
    thread1 = Thread(target=increase, args=(lock,))
    thread2 = Thread(target=increase, args=(lock,))

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()

    print("End value:", db_value)



#  now i want to use queue to share data between threads. I will use the queue module in Python to create a thread-safe queue that can be used to pass data between threads. Here's an example of how to use a queue with threads:



import threading
from queue import Queue
# here we can see how thread process is finished and get proper work related to proper threads
#  with lock how it's work let's see

def worker(q, lock):
    while True:
        item = q.get()

        with lock :
            print(f'[{time.strftime("%H:%M:%S")}] {threading.current_thread().name} got item {item}')
            time.sleep(2)  # longer delay so you can notice the thread activity clearly
            print(f'[{time.strftime("%H:%M:%S")}] {threading.current_thread().name} finished item {item}')
        q.task_done()


if __name__ == "__main__":
    q = Queue()
    lock = Lock()
    num_treads = 10

    # Create and start worker threads
    for i in range(num_treads):
        t = Thread(target=worker, args=(q, lock), name=f"Worker-{i + 1}")
        t.daemon = True  # Daemon threads will exit when the main program exits
        t.start()

    # Add items to the queue
    for item in range(1, 21):
        q.put(item)
        print(f'[{time.strftime("%H:%M:%S")}] Main thread added item {item}')

    # Wait for all items to be processed
    q.join()

    print("All items have been processed.")


