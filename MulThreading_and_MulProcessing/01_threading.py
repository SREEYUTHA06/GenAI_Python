"""

* Concurrency: Doing multiple tasks at once. 
	eg. OS switching between processes so quicklt. 

* Parallelism: Doing multiple tasks at the exact same time. Using multiple cores/cpu to achieve this.


Important Diff

In concurrency, we get the response immedietly, whereas in parallelism, all the cores have to be complete their task, and then merge to reach the final solution and then only we can get the response. 

In real world none is better than the other. Instead each of them have their own use cases.  


# Concurrency and Parallelism in Python 

Topic : Module in Python
------------------------
-- Concurrency : threading.Thread & asyncio (closely associated with concurrency)
-- Parallelism : multiprocessing.Process & concurrent.futures.ProcessPoolExecutor 


"""

import threading
import time


def take_orders():
	for i in range(1,4):
		print(f"Taking order for #{i}")
		time.sleep(1) # some complex optn which takes some time.

def brew_chai():
	for i in range(1,4):
		print(f"Brewing chai for #{i}")
		time.sleep(3) 


# both methods work synchronously hand-in-hand, so we'll make two threadss
# take two threads, kind of two waiters doing two seperate tasks, one is taking orders and another brewing chai

# creating thread
order_thread = threading.Thread(target=take_orders)
brew_thread = threading.Thread(target=brew_chai)

# invoking (start) threads
order_thread.start()
brew_thread.start()

# two different threads working on two different processes, this is multithreading example.

# wait for both to finish
order_thread.join()
brew_thread.join()

print(f"All orders taken and chai brewed")

"""

KEY TAKEAWAY: we use only one core which is getting engaged, but we used multiple threads which are getting switched very frequently and they are performing the task,, this is multithreading,, we are doing Concurrency.

"""
