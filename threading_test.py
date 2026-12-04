import threading
import time

class ThreadTest:
    def __init__(self):
        thread = threading.Thread(target=self.thread, daemon=True)
        thread.start()
        time.sleep(10)

    def thread(self):
        while True:
            print("hi")
            time.sleep(1)

thread_test = ThreadTest()




'''

import threading
import time

def square(num):
    while True:
        print(f"Square: {num*num}")
        time.sleep(1)

def cube(num):
    while True:
        print(f"Cube: {num*num*num}")
        time.sleep(1)

t1 = threading.Thread(target=square, args=(4,))
#t2 = threading.Thread(target=cube, args=(4,))

t1.start()
#t2.start()
t1.join()
#t2.join()

print("Done!")
'''
