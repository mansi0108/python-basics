from multiprocessing import Process , Value , Array, Lock, Queue
import os
import time

#lock prevents another process to access the same resourse at same time

# def square_number():
#     for i in range(100):
#         i*i 
#         time.sleep(0.1)  # Simulate some work

# process = []

# num_processes = os.cpu_count()
# print(f"Number of CPU cores: {num_processes}")

# for i in range(num_processes):
#     p = Process(target=square_number)
#     process.append(p)

# for p in process:
#     p.start()


# for p in process:
#     p.join()

# print("All processes finished.")


# best prectice is to use lock context manager
# def add_100(number, lock):
#     for i in range(100):
#         time.sleep(0.01)
#         with lock:
#             number.value += 1

# if __name__ == '__main__':

#     lock = Lock()
#     shared_number = Value('i', 0)  # Shared integer
#     print("number at beginning: ", shared_number.value)

#     p1=Process(target=add_100, args=(shared_number, lock))
#     p2=Process(target=add_100, args=(shared_number, lock))

#     p1.start()
#     p2.start()

#     p1.join()
#     p2.join()

#     print("number at end: ", shared_number.value)


# now here output will not be 200 its any random number smaller than 200 becasue here race condition is there   
#race condition occur when two processes or threads are trying to access the same resource at the same time
# so remove the race condition we use lock 


# now for shared_array


# def add_100(numbers, lock):
#     for i in range(100):
#         time.sleep(0.01)
#         with lock:
#            for i in range(len(numbers)):
#                numbers[i] += 1

# if __name__ == '__main__':

#     lock = Lock()
#     shared_array = Array('d', [0.0, 100.0, 200.0])  # Shared integer
#     print("number at beginning: ", shared_array[:])

#     p1=Process(target=add_100, args=(shared_array, lock))
#     p2=Process(target=add_100, args=(shared_array, lock))

#     p1.start()
#     p2.start()

#     p1.join()
#     p2.join()

#     print("number at end: ", shared_array[:])



# 


def square(numbers, q):
    for n in numbers:
        
        q.put(n * n)

def negative(numbers,q):
    for i in numbers:
        q.put(-1 * i)   


if __name__ == '__main__':
    numbers=range(1,100)
    print("numbers: ", numbers) 
    q=Queue()   

    p1=Process(target=square,args=(numbers,q))
    p2=Process(target=negative,args=(numbers,q))   

    p1.start()
    p2.start()  

    p1.join()   
    p2.join()


    while not q.empty():
        print(q.get())
    